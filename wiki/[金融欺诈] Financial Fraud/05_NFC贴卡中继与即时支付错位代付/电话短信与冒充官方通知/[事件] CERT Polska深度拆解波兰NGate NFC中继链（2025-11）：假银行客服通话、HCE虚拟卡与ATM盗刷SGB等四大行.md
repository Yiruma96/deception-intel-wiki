# [事件] CERT Polska深度拆解波兰NGate NFC中继链（2025-11）：假银行客服通话、HCE虚拟卡与ATM盗刷SGB等四大行

* **攻击类型**：移动金融木马 / NFC 中继盗刷（NFC Relay）与双通道语音短信社工钓鱼（假冒银行客服通话 + 身份确认短信 + 应用内诱导贴卡输 PIN + HCE 虚拟卡 ATM 无卡取现）
* **活跃时间与地区**：2025 年 11 月 3 日由 CERT Polska（Kacper Ratajczak）发布深度分析（此前数月持续捕获在野样本；样本解密配置时间戳 `ttd` 为 `1761668025`，对应 2025 年 10 月下旬） · 波兰（定向针对 SGB、Santander、PKO、ING 四家波兰银行客户） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：
  * 恶意家族：NGate（Android NFC Relay 木马套件，支持 Reader 读卡端与 Emitter 模拟端双角色）
  * 仿冒对象：波兰 SGB（示例样本 `SGB.apk`）、Santander、PKO、ING 四家银行移动应用/核验界面
  * 分发路径：`files[.]fm/u/yfwsanu886`
  * 解密恢复的 C2 节点：`91.84.97.13:5653`（配置：`tls := false`、`mode := card`、`reader := true`、`uniqueID := 395406`、`sharedToken := c2458bfc-9cb4-4998-b814-d3686b0fe088`、`ttd := 1761668025`）
  * 关键组件与类名：`rha.dev.p031me.SuperMain` / `rha.dev.me.SuperMain`、`rha.dev.me.nfc.hce.ApduService`（`HostApduService`）、`rha.dev.me.util.Globals`、`libapp.so`、`rha.dev.p031me.net.transport.Transport`、`rha.dev.p031me.net.NetMan`、`rha.dev.p031me.net.c2s.CardData`、`rha.dev.p031me.pinlibrary.PinCodeField`
  * 声明权限：`android.permission.NFC`、`android.permission.ACCESS_NETWORK_STATE`、`android.permission.INTERNET`、`android.permission.BIND_NFC_SERVICE`
  * APK 签名证书 SHA-256 摘要（`SGB.apk`）：`b3a935de8a8be2ce2350fd90936b51650316475b478795ce9cf8ffaf6e765709`
  * 样本 MD5 哈希（IOC）：`2cee3f603679ed7e5f881588b2e78ddc`、`701e6905e1adf78e6c59ceedd93077f3`、`2cb20971a972055187a5d4ddb4668cc2`、`b0a5051df9db33b8a1ffa71742d4cb09`、`bcafd5c19ffa0e963143d068c8efda92`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼邮件/短信触达与第三方网盘侧载安装

* **行为序列与强迫交互**：
  1. 受害者收到冒充银行或相关机构发出的钓鱼邮件或短信，内容谎称出现技术故障或安全事件。
  2. 信息内附链接将受害者引导至诱导安装 Android 应用的页面，随后从文件分享站 `files[.]fm/u/yfwsanu886` 下载并侧载安装伪装的银行核验 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼邮件或短信以发生技术故障或安全事件（"a technical problem or a security incident"）为借口，通过附带链接将受害者导向诱导安装 Android 应用的下载页。

#### 阶段 2：假冒银行客服语音来电与“身份确认短信”双重背书

* **行为序列与强迫交互**：
  1. 诈骗分子冒充银行员工拨打受害者电话，以“确认身份”为名对侧载应用的合理性与必要性进行话术背书，全程催促受害者配合操作。
  2. 与通话同步，受害者手机收到一条发件人标识为 `SgbDB` 的短代码短信，正文明确宣称受害者正在与银行安全部门顾问通话，借“官方短信核验客服身份”的反制心理彻底打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【伪造银行安全部门身份确认短信（发件人：`SgbDB`，来自报告原图实景）】**
> * `"Szanowny kliencie! W tym momencie prowadzi Pani rozmowę z Działem Bezpieczeństwa. Doradca Renata Sobieska"`（直译：“尊敬的客户！您目前正在与安全部门通话。顾问 Renata Sobieska”）
>
> **【原文转述话术】**
> * 诈骗分子在通话中自称银行工作人员，以「确认身份（"confirm identity"）」并说明该应用的验证用途为由，引导受害者信任并打开刚安装的恶意应用。

![阶段 2 实景（报告原图）：发件人为 SgbDB 的伪造银行安全部门身份确认短信界面，声称客户正在与顾问 Renata Sobieska 通话以背书假客服来电](../../../assets/report_screenshots/p1_perm/cert-pl-ba8fac85cb_2843c4b1.png)

#### 阶段 3：应用内定制四大行界面引导“贴卡 + 输入 PIN 码”

* **行为序列与强迫交互**：
  1. 受害者打开侧载应用后，界面根据目标银行样本（SGB、Santander、PKO 或 ING）展示与对应银行品牌高度一致的核验视图。
  2. 应用界面指示受害者进行卡片核验，要求其将实体银行支付卡贴靠在手机背面 NFC 感应区进行读取。
  3. 卡片基本元数据被识别并绘制展示（卡号 PAN、有效期、依据 AID 匹配的卡组织图标如 Mastercard、Visa、MIR、银联等）后，界面弹出定制数字键盘组件（`PinCodeField`），要求受害者输入实体银行卡的 PIN 码（默认 4 位）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用内通过高度仿冒目标银行（SGB、Santander、PKO、ING）风格的核验界面，提示受害者验证支付卡（"verify card"），要求将实体卡贴近手机并随后通过屏幕键盘输入银行卡 PIN 码。

#### 阶段 4：NFC APDU 流量与 PIN 实时中继及 ATM 无卡盗刷

* **行为序列与强迫交互**：
  1. 受害者贴卡期间，工作在 `reader=true` 模式的木马读取实体卡的 EMV 数据（PAN、有效期、AID 列表及实时 NFC APDU 交互数据），由 `NetMan` 封装为 `OP_CARD_DISCOVERED` 消息并通过明文 TCP 帧协议实时发送至代理 C2（`91.84.97.13:5653`）。
  2. 受害者在屏幕键盘输满 4 位数字的瞬间，`PinCodeField` 的 `TextWatcher` 延迟 100 毫秒将完整 PIN 字符串发布至内部事件总线，`NetMan.m153E` 立即以 `OP_PIN_REQ` 操作码将 PIN 码单独外传至 C2；C2 返回 `OP_PIN_VALID` / `OP_PIN_INVALID` 控制前端 UI 响应，同时 `CardData.m87l()` 亦携带 PIN 字段。
  3. 守候在 ATM 机旁的同伙手机运行同家族应用（Emitter 角色，注册了 `category="payment"` 的 `HostApduService` 模拟虚拟银行卡），接收由 C2 转发的实时 NFC 交互帧与受害者 PIN 码，直接向 ATM 终端重放卡片通讯协议并完成无卡现金盗取。
  4. 任务完成后或需要隐藏痕迹时，服务端可下发 `OP_SHUTDOWN_EMITTER` 指令触发应用隐藏与断连；若配置解密或校验失败，原生层亦可回调 `safeExit()` 禁用桌面启动器图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **入口与权限声明（`AndroidManifest.xml`）**：
  * 入口 Activity 为 `rha.dev.p031me.SuperMain`（`singleTask`、`portrait`）。
  * 显式申请 `android.permission.NFC`、`android.permission.ACCESS_NETWORK_STATE`、`android.permission.INTERNET`。
  * 注册导出服务 `rha.dev.me.nfc.hce.ApduService`（权限 `android.permission.BIND_NFC_SERVICE`，Action 为 `android.nfc.cardemulation.action.HOST_APDU_SERVICE`，引用 `@xml/hce`）。
* **HCE 支付服务声明（`res/xml/hce.xml`）与 Emitter 中继实现**：
  * 设置 `android:requireDeviceUnlock="false"`，在 `other` 与 `payment` 两个 `aid-group` 中均注册 `F001020304050607`，使应用可作为支付类 HCE 服务在不解锁屏幕的情况下被 NFC 协议栈唤醒。
  * `ApduService.processCommandApdu` 将收到的终端 APDU 指令封装为 `C0160a` 对象经内部事件总线转发至上游，并返回空字节数组（`new byte[0]`）实现纯中继交互。
* **Native 层（`libapp.so`）基于签名证书哈希的 XOR 配置解密与自毁防篡改**：
  * `rha.dev.me.util.Globals` 静态代码块加载 `libapp.so`，`m28b(Context)` 在应用启动早期调用 `init(context)` 与 `loadNConfig(context, context.getAssets())`。
  * `get_cert_sha(JNIEnv*, unsigned char* out)` 通过 `PackageManager.getPackageInfo(..., GET_SIGNATURES)` 提取首个 DER 编码 X.509 签名证书并计算 SHA-256（32 字节），以此作为循环 XOR 密钥逐字节解密 `assets/____` 中的 ASCII-Hex 配置密文（`pt[i] = ct[i] ^ key[i & 31]`）。
  * 使用 `getline` 按 `key := value` 格式逐行解析至 `configMap`，并调用 `verifyCnf(env)` 校验；若解密或校验异常，立即回调 Java 层 `safeExit()` 禁用启动器入口。
  * 解密得到的本样本配置如下：
```text
host := 91.84.97.13
port := 5653
sharedToken := c2458bfc-9cb4-4998-b814-d3686b0fe088
tls := false
mode := card
reader := true
uniqueID := 395406
ttd := 1761668025
```
* **自定义明文分帧 TCP 协议与操作码分发（`Transport`、`C0256c`、`C0255b`、`NetMan`）**：
  * 底层传输支持明文 TCP（`z/a.java`，当 `tls=false` 时启用）与 TLS（`z/b.java`）两种实现；`host()` 与 `port()` 均由 JNI 从解密配置返回。
  * 客户端发送线程 `p038y.C0256c` 采用大端序分帧：`int32 len | int32 opcode | body`；接收线程 `p038y.C0255b` 读取 `len`（上限 `104857600` 字节）与 `body` 交由 `NetMan.mo114b` 反序列化为 `ServerData`。
  * `NetMan.m150H` 自动附加 `sharedToken()`、角色标识（`Globals.reader() ? TYPE_READER : TYPE_EMITTER`）与 `uniqueID()` 发送；入站处理 `OP_SYN`（回 `OP_ACK`）、`OP_PIN_VALID`、`OP_PIN_INVALID`、`OP_PSH`（下发 APDU）、`OP_SHUTDOWN_EMITTER`（隐藏应用并断开），并每 7 秒发送一次 `OP_PING` 保活。
* **EMV 解析、UI 绘制与实时 PIN 窃取（`FragmentC0191s`、`CardData`、`PinCodeField`）**：
  * `FragmentC0191s.m245w` 提取 `C0068c` 中的卡号 PAN、有效期 `YYMM` 及 AID 前缀（匹配 `A000000004` Mastercard、`A000000003` Visa、`A000000658` MIR、`A000000333` UnionPay 图标），`NetMan.m154D` 立即触发 `OP_CARD_DISCOVERED`。
  * `PinCodeField`（继承 `EditText`）在输入长度达到 `f429e`（默认 4）后 100 毫秒发布 PIN，由 `NetMan.m153E` 通过 `OP_PIN_REQ` 实时外传至 C2；`CardData.m87l()` 通过 JNI `toBytesNative(num, aids, pin, exp, confirmed)` 序列化全量卡密信息。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of NGate malware campaign (NFC relay) - CERT Polska](https://cert.pl/en/posts/2025/11/analiza-ngate)
