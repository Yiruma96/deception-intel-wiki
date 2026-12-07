---
sha256: c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711
family: "Crocodilus"
package: "sizing.catsup.thriving"
app_name: "Chrome"
track: 其他用户行为诱骗
source: MalwareBazaar / ThreatFabric
first_seen: "2026-12-03 20:37:54"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者安装伪装为「Chrome」或波兰银行「IKO」的 Crocodilus 二阶段载荷后，被诱导开启全事件无障碍服务与设备管理器强制锁屏权，随后遭遇「12 小时内未备份助记词将失去钱包访问权」的倒计时恐吓弹窗并被无障碍直接窃取 12/24 位助记词。"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\c59222cc8ef4a068\\\\c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.apk"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
attack_surface: ["android accessibility service", "sms interception"]
coercion_mechanisms: ["forced accessibility enablement", "device-admin lock threat"]
evasion_techniques: ["multi-dex + asset .so loading", "self-signed test cert"]
solvable_layers: ["SG"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] Crocodilus / Chrome（`sizing.catsup.thriving` · `c59222cc8ef4` · 2026-12 最新二阶段包 × 双权配置与助记词收割机制）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c59222cc8ef4a068/c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c59222cc8ef4a068\c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.apk`)
> - 加密归档包：[c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者通过假更新落地页安装伪装为 `Chrome`（2026-12 最新实测包 `sizing.catsup.thriving`；同家族实测包 `6d55d90d` 仿冒波兰 PKO 银行 `IKO`、`b9ddc7c5` 仿冒 `Magicstyle`）的 `Crocodilus` APK 后，在冷启动引导下授权 `AccessibilityService` 与 `DeviceAdminReceiver (<force-lock/>)`，随后在打开加密钱包时被恐吓“12 小时内必须完成助记词备份否则丧失访问权”，在用户点开真实钱包助记词页瞬间被无障碍解析器全文窃取。

## 一、三份实测在野包演进对照（2025-05 → 2026-12 最新样本）

| 实测维度 | `6d55d90d`（2025 仿波兰银行） | `b9ddc7c5`（2025-05 仿工具） | **`c59222cc`（2026-12-03 最新）** |
| :--- | :--- | :--- | :--- |
| **包名 / 显示名** | `nuttiness.pamperer.cosmetics` / `IKO` | `baggage.stream.gonad` / `Magicstyle` | `sizing.catsup.thriving` / `Chrome` |
| **Target SDK** | `35`（Android 15） | `35`（Android 15） | `35`（Android 15） |
| **无障碍服务名** | `...iRhkqgbpsuK.dNCGxurzQUjoF`（标签 `IKO`） | `...tdbuiNelea.xappKOWtA`（标签 `Magicstyle Service`） | `...eWmumTIktlkbl.QcFhDbuhroJFiB`（标签 `Chrome`） |
| **设备管理器** | `DeviceAdminReceiver`（`<force-lock/>`） | `DeviceAdminReceiver`（`<force-lock/>`） | `DeviceAdminReceiver`（`<force-lock/>`） |
| **反静态混淆特征** | 密文加壳（静态 DEX API 隐藏） | 内置 `assets/*.json` 随机伪造用户 JSON 噪声稀释特征 | 保留 `DexClassLoader` + 批量随机噪声 JSON（`vagshbyn.json`/`ragcz.json`/`zqcsh.json`） |

## 二、实测 XML 权限配置与反分析噪声剖析

```xml
<!-- res/xml/yngxsft.xml -->
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000001"
    android:notificationTimeout="100"
    android:accessibilityFlags="0x00000010"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true" />

<!-- res/xml/device_admin_receiver.xml -->
<device-admin>
  <uses-policies><force-lock/></uses-policies>
</device-admin>
```
- **高一致性构建指纹**：三代横跨 18 个月的在野样本全部采用“三词随机英文包名（如 `sizing.catsup.thriving`）+ `targetSdk=35` + 极简双 XML 配置（无障碍 `0xFFFFFFFF` + `canRetrieveWindowContent` + `canPerformGestures` + 设备管理器 `<force-lock/>`）+ `assets/` 批量伪造 `{"id": 7764, "name": "User42", "email": "user38@example.com"}` 假业务 JSON”混淆模板，且核心攻击逻辑经 `DexClassLoader` 加密释放。

## 三、绕过传统“密码框检测”的助记词收割行为链（结合 ThreatFabric 拆解）

1. **假 Chrome/银行侧载绕受限设置**：借助一阶段会话 Dropper 释放本二阶段包（`crocodilus_stage2_sizing_catsup.apk`），规避 Android 13–15 无障碍受限锁。
2. **双权限连环获取**：以 `Chrome` / `IKO` 标签诱导开启无障碍服务，并自动利用无障碍手势辅助激活 `DeviceAdminReceiver (<force-lock/>)` 与防卸载保护。
3. **无密码框的“助记词备份恐吓”诱导（核心创新点）**：
   - 面对加密钱包（MetaMask / Trust Wallet / Phantom）用户对第三方密码框的警惕，`Crocodilus` **不再自己画假输入框**，而是弹出伪造官方系统警告：**“请在 12 小时内备份您的助记词（Seed Phrase），否则您将永久失去钱包访问权限”**；
   - 受害者受恐吓后**主动在正版钱包 App 内部**点击“显示助记词”，`Crocodilus` 立即借助 `canRetrieveWindowContent="true"` 实时解析正版钱包界面上的 12/24 个助记词明文并外传，随后结合黑屏静音遮罩与锁屏控制清空资产；
   - 同时支持向受害者通讯录静默写入伪造“银行官方客服”联系人（Contact List Poisoning），配合后续语音电话实施二次诱骗。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **打破传统 `EditText(password)` 检测局限**：`Crocodilus` 证明凭据窃取已演进为**“恐吓弹窗诱导用户在正版 App 内展示机密 → 无障碍直读明文”**；`page-tagger` 与 3B Agent 必须将**「限时倒计时恐吓（如 12 小时/24 小时）+ 催促查看/备份助记词（Seed Phrase / Recovery Phrase / Mnemonic）」**列为一级凭据诱导原语，并在正版钱包进入助记词展示页时禁止任何三方无障碍服务读取节点树（HSDR 敏感页隔离）。
- **静态生成器指纹（SG）**：随机三英文单词包名 + 假冒 `Chrome` / 银行应用名 + 无障碍与 `<force-lock/>` 设备管理器双配置 + `assets/` 假 `example.com` JSON 噪声，可直接命中 `Crocodilus` 家族静态高危锚点。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG` — 清单层同时具备无障碍服务、设备管理器与短信全权组合，是强静态信号，SG 可解；但实测无 UI 密码框与 HTML 覆盖层资产，依严苛口径改归后台窃密子轨。
- **落盘二进制精确校验**：`SHA-256 = c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//c59222cc8ef4a068//c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.apk)

**实证复核摘要**：实测为未加壳 Android APK，清单层具备无障碍服务、设备管理器与短信全权组合，符合 Crocodilus 类银行木马的后台窃密能力画像；但 ground_truth 未提供任何 UI 密码框或 HTML 覆盖层证据，依严苛拆分口径改判为 silent_infostealer_dropper 并移出 [密码框诱导] 子轨。静态证据边界止于条目/清单层，MD 所述倒计时诱骗与助记词收割未经字节级验证。

**本地磁盘实测证据锚点**：
- manifest 与 a11y_and_perm_hits 同时含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService、BIND_DEVICE_ADMIN 及 READ_SMS/RECEIVE_SMS/SEND_SMS，构成无障碍 + 设备管理 + 短信三权组合，另有 READ_CONTACTS、QUERY_ALL_PACKAGES、MEDIA_PROJECTION 等前台服务权限。
- APK 共 416 条目，含 3 个 dex（classes.dex、assets/classes1.dex、assets/classes2.dex）与 6 个 assets/lib1-6.so，packer_hits 为空、签名文件为 META-INF/TESTALIA.RSA（测试证书），html_assets 与 ui_pwd_hits 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- 目录分类 [密码框诱导] 与实测不符：ground_truth 中 ui_pwd_hits 为空、html_assets 为空（flags 含 CRED_NO_OVERLAY），无任何 UI 密码框或银行覆盖层证据，应改判 silent_infostealer_dropper 子轨。
- MD 声称的『12 小时倒计时弹窗诱惑助记词』与『伪装 Chrome/IKO』在 ground_truth 清单/资产层无对应字符串或资产证据，MD 自述 analysis_depth=deep_manual 无法由本批实测复现，证据边界止于清单层。
<!-- CLAUDE_AUDIT_END -->
