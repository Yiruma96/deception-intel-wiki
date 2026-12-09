# [事件] Android硬件密钥证明链跨设备中继绕过完整性检测（Quarkslab）

* **攻击类型**：端侧环境完整性校验绕过（Remote Key Attestation · 跨设备硬件密钥证明链中继与 Frida 运行时 Hook 注入）
* **活跃时间与地区**：2026-08-11（Quarkslab 安全研究员 Eric Le Guevel 公开机理剖析、Frida 中继工具及完整复现实验仓库；关联 Guardsquare 于 2026-01-27 从防御侧披露的 Remote Key Attestation 攻击模型） · 全球范围（面向 Android 13 及以上现代设备 TEE / StrongBox 硬件密钥证明体系，波及依赖硬件证明校验设备锁定与 Verified Boot 状态的各类银行应用、支付钱包及身份验证 SDK）
* **涉事软件与样本**：复现代码仓库：`github.com/quarkslab/android-hardware-attestation-demo`；受测客户端应用：`com.quarkslab.attestation.demo`（`apps/QuarkslabAttestationDemo`，含 `MainActivity`、`KeystoreAttestation`、`AttestedKey`）；洁净设备证明服务（Oracle）应用：`com.quarkslab.attestation.server`（`apps/QuarkslabAttestationServer`，监听端口 `8080`，提供 `GET /status`、`POST /attest`、`GET /attest?nonce=<base64url>`）；校验后端与插桩工具：`backend/attestation_backend.py`（提供 `POST /nonce` 与 `POST /verify`）、`instrumentation/`（Frida JavaScript Agent 与 Python 控制端）；核心系统组件与接口：`AndroidKeyStore`、`KeyPairGenerator`、`KeyGenParameterSpec.Builder.setAttestationChallenge`、`java.security.KeyStore.getCertificateChain`、KeyMint（Android 12+，Schema v500，前身 Keymaster）、RKP（Remote Key Provisioning，Android 16 起全面取代出厂批处理密钥）、X.509 证明扩展 OID `1.3.6.1.4.1.11129.2.1.17`（`KeyDescription`、`[704] RootOfTrust`、`[709] attestationApplicationId`）、Google 证书吊销状态接口 `https://android.googleapis.com/attestation/status`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：受控已 Root 设备运行目标应用触发硬件证明阻断

* **行为序列与强迫交互**：
  1. 分析人员或攻击者在已解锁 Bootloader 并获取 Root 权限的测试手机上运行目标金融/支付应用（以演示客户端 `com.quarkslab.attestation.demo` 为例），以便在运行期进行 Hook、追踪或内存转储。
  2. 目标应用首先向服务端 `POST /nonce` 请求一次性随机挑战值（unpadded base64url 编码），随后调用本地 `KeystoreAttestation.generateAttestedKey(challenge)` 通过 `AndroidKeyStore` 在 TEE 或 StrongBox 中生成带证明挑战的密钥对，并将 `KeyStore.getCertificateChain()` 返回的 X.509 证书链提交给服务端 `POST /verify`。
  3. 由于设备 Bootloader 已解锁，安全硬件（TEE / StrongBox）在 Verified Boot 阶段采集的底层度量值如实写入 `KeyDescription` 的 `hardwareEnforced` 授权列表 `[704] RootOfTrust` 中，报告 `deviceLocked=false` 且 `verifiedBootState=Unverified`。
  4. 服务端校验器验证签名链与 `attestationChallenge` 后读取 `hardwareEnforced` 中的 `RootOfTrust`，直接拒绝该设备并回传 `HTTP 400` 错误（`valid: false`、`Bootloader is unlocked (deviceLocked is false)`），阻断客户端进入敏感功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：部署洁净设备证明服务（Oracle）并向受控机注入 Frida Hook

* **行为序列与强迫交互**：
  1. 攻击者无需攻击 TEE/StrongBox 硬件或提取泄露的 `keybox`，而是准备第二台未解锁 Bootloader、运行官方原厂系统（Verified Boot 状态为绿色 `Verified`）的洁净 Android 手机，并在其上安装启动 `com.quarkslab.attestation.server`。
  2. 该洁净服务应用在局域网 `8080` 端口启动本地 HTTP 服务器（如 `http://192.168.1.203:8080`）并保持屏幕常亮以防系统休眠限流，对外暴露 `/attest` 接口专门代为生成真实硬件证明链。
  3. 与此同时，攻击者在 PC 控制端通过 Python Frida 绑定经 USB 附加（`attach` 或 `spawn`）到已 Root 手机上的目标应用进程，加载 Frida Agent，精准劫持证明衔接点：在演示应用中为 `KeystoreAttestation.generateAttestedKey`，在真实目标应用中则为更底层的通用调用链 `KeyGenParameterSpec.Builder.setAttestationChallenge`（入参处）与 `java.security.KeyStore.getCertificateChain`（出参处）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：洁净未修改设备上运行的 Quarkslab 证明服务端应用监听 8080 端口待命应答 nonce 挑战](../assets/report_screenshots/p1_perm/blog-quarkslab-com-87a1d6be5b_d46a5205.png)

#### 阶段 3：实时拦截挑战并跨设备中继生成真实硬件证书链

* **行为序列与强迫交互**：
  1. 在已 Root 设备上触发目标应用的认证流程后，客户端从服务端拿到 `nonce` 并进入 `generateAttestedKey(challenge)`。
  2. Frida Agent 替换了原方法实现且**完全不调用本地原始方法**（本地 Keystore 永不触发，因而不会产生泄露已解锁状态的证书链）。
  3. Agent 将传入的原始 `challenge` 字节数组按与服务端一致的无填充 base64url 规则（`Base64.NO_PADDING | Base64.NO_WRAP | Base64.URL_SAFE`，即标志位 `1 | 2 | 8`）无损编码回 `nonce` 字符串，通过 `send({ event: 'attestation_request', nonce })` 发送给 Python 控制端，并调用 `recv('response', ...)` 与 `op.wait()` 阻塞当前应用线程，将异步通信转为同步等待。
  4. Python 控制端收到 `attestation_request` 后，将 `nonce` 通过 `POST http://<clean-device>:8080/attest` 转发给洁净设备；洁净设备使用真实 TEE/StrongBox 硬件调用 `KeyPairGenerator` 生成携带该 `challenge` 的密钥与证书链，并原封不动返回包含 `nonce` 和 `chain` 数组的 JSON 响应体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：回注合法证书链绕过服务端单次完整性校验

* **行为序列与强迫交互**：
  1. Python 控制端通过 `script.post({"type": "response", "payload": chain})` 将洁净设备生成的真实证书链回传给已 Root 设备上的 Frida Agent（即便网络请求异常也回传空数组以防目标线程永久卡死）。
  2. Agent 唤醒阻塞线程，将返回的 Base64 编码证书列表封装为 `java.util.ArrayList` 并构造返回对象 `AttestedKey.$new(remoteChain, 'StrongBox (relayed)', null)`，使其类型与结构与本地生成结果完全一致。
  3. 目标应用随后将 `nonce` 与中继来的 `chain` 提交至后端 `POST /verify`；由于证书链确实由真机安全硬件签发、可溯源至 Google Hardware Attestation Root、未在吊销列表中、绑定了正确 `attestationChallenge`，且 `hardwareEnforced` 中的 `RootOfTrust` 为 `deviceLocked=true` 与 `verifiedBootState=Verified`，后端验证全部通过并返回 `HTTP 200`（`valid: true`、`hardware_backed: true`），已 Root 设备成功解锁后续受保护业务。
  4. **攻击前提与受限边界**：Quarkslab 明确指出，该简单中继能成功依赖两个常见后端实现缺陷：（a）后端未校验证书扩展 `softwareEnforced` 下 `[709] attestationApplicationId` 中的包名（`packageName`）与签名证书 SHA-256 摘要（`signatureDigests`）——在本中继中该字段记录的是 `com.quarkslab.attestation.server` 而非目标客户端，一旦后端结合锁定状态验证 `[709]` 即可立即拒绝跨应用测试中继；（b）后端将证明用作单次准入闸门（one-shot gate）而不在同一会话后续流程要求客户端使用该受证明私钥签名挑战（Proof of Possession）；若后端增加后续私钥签名校验，攻击者则需将单次中继升级为整条会话全程在线的签名代理（增加延迟与维护成本，但仍非绝对不可中继）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：已 Root 设备的演示客户端接收中继证书链后通过服务端校验，界面显示 ATTESTATION VALID 及 StrongBox (relayed)](../assets/report_screenshots/p1_perm/blog-quarkslab-com-87a1d6be5b_d8fe1897.png)

---

### 真实样本静态逆向与代码对抗特征

* **X.509 证明扩展核心 ASN.1 结构（OID `1.3.6.1.4.1.11129.2.1.17`，KeyMint 5 / Schema v500）**：

```asn1
KeyDescription ::= SEQUENCE {
    attestationVersion       INTEGER,        # Value 500
    attestationSecurityLevel SecurityLevel,  # Software(0) / TrustedEnvironment(1) / StrongBox(2)
    keyMintVersion           INTEGER,        # Value 500
    keyMintSecurityLevel     SecurityLevel,
    attestationChallenge     OCTET_STRING,
    uniqueId                 OCTET_STRING,
    softwareEnforced         AuthorizationList,  # 含 [709] attestationApplicationId
    hardwareEnforced         AuthorizationList,  # 含 [704] RootOfTrust
}

RootOfTrust ::= SEQUENCE {
    verifiedBootKey          OCTET_STRING,
    deviceLocked             BOOLEAN,
    verifiedBootState        VerifiedBootState,  # Verified(0) / SelfSigned(1) / Unverified(2) / Failed(3)
    verifiedBootHash         OCTET_STRING,
}

AttestationApplicationId ::= SEQUENCE {
    packageInfos             SET OF AttestationPackageInfo,
    signatureDigests         SET OF OCTET_STRING,
}

AttestationPackageInfo ::= SEQUENCE {
    packageName              OCTET_STRING,
    version                  INTEGER,
}
```

* **客户端与洁净服务端的标准硬件证明调用接缝（Kotlin）**：

```kotlin
fun generateAttestedKey(challenge: ByteArray): AttestedKey {
    val spec = KeyGenParameterSpec.Builder(
        KEY_ALIAS,
        KeyProperties.PURPOSE_SIGN or KeyProperties.PURPOSE_VERIFY
    )
        .setAlgorithmParameterSpec(ECGenParameterSpec("secp256r1"))
        .setDigests(KeyProperties.DIGEST_SHA256)
        .setAttestationChallenge(challenge)
        .setIsStrongBoxBacked(strongBox)
        .build()

    KeyPairGenerator.getInstance(KeyProperties.KEY_ALGORITHM_EC, "AndroidKeyStore").apply {
        initialize(spec)
        generateKeyPair()
    }
    // ... export chain with keyStore.getCertificateChain(KEY_ALIAS)
}
```

* **Frida 运行时 Hook 与同步中继 Agent 代码（`frida-java-bridge`）**：

```typescript
import Java from 'frida-java-bridge';

const PACKAGE = 'com.quarkslab.attestation.demo';
// android.util.Base64 flags: NO_PADDING(1) | NO_WRAP(2) | URL_SAFE(8).
const BASE64_URL = 1 | 2 | 8;

Java.perform(() => {
  const KeystoreAttestation = Java.use(`${PACKAGE}.KeystoreAttestation`);
  const AttestedKey = Java.use(`${PACKAGE}.AttestedKey`);
  const Base64 = Java.use('android.util.Base64');
  const ArrayList = Java.use('java.util.ArrayList');

  KeystoreAttestation.generateAttestedKey.implementation = function (challenge: any) {
    const nonce = Base64.encodeToString(challenge, BASE64_URL);
    send({ event: 'attestation_request', nonce });

    let chain: string[] = [];
    const op = recv('response', (message: any) => {
      chain = (message.payload as string[]) ?? [];
    });
    op.wait();

    const remoteChain = ArrayList.$new();
    chain.forEach((cert) => remoteChain.add(cert));

    // AttestedKey(List<String> chainBase64, String requestedLevel, String? fallbackReason)
    return AttestedKey.$new(remoteChain, 'StrongBox (relayed)', null);
  };

  send({ event: 'ready', hook: `${PACKAGE}.KeystoreAttestation.generateAttestedKey` });
});
```

* **Python 控制端转发核心逻辑与服务端 `[709] attestationApplicationId` 缓解校验**：

```python
# 控制端拦截 nonce 并转发至洁净设备 /attest 接口
def on_message(message, data):
    if message["type"] != "send":
        return
    payload = message["payload"]
    if payload.get("event") != "attestation_request":
        return
    nonce = payload.get("nonce")
    chain = []
    try:
        response = requests.post(base_url, json={"nonce": nonce}, timeout=timeout)
        body = response.json()
        if response.ok and "chain" in body:
            chain = body["chain"]
    except Exception as exc:
        print(f"[!] Server request failed: {exc}")
    script.post({"type": "response", "payload": chain})
```

```python
# 后端防御补全：必须先确认 hardwareEnforced 中 device_locked=True 且 verified_boot_state=="Verified"，
# 再校验 softwareEnforced 中 [709] attestationApplicationId 的包名与签名摘要
if attestation["application_package"] != EXPECTED_PACKAGE:
    return "Attestation was generated by a different application"
if EXPECTED_SIGNER_SHA256 not in attestation["application_signatures"]:
    return "Attestation application signature does not match"
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Quarkslab (2026-08-11) — Bypassing Android Hardware Attestation from the Analyst's Chair](https://blog.quarkslab.com/bypassing-android-hardware-attestation.html)
