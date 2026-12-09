# [事件] AOSP官方APK Signature Scheme v3密钥轮换与Android 17 v3.2后量子混合签名规范：防签名降级与侧载篡改校验

* **攻击类型**：重打包仿冒侧载（Repackaged Sideloading）与签名剥离/降级对抗（Signature Stripping / Downgrade Attack），常伴随「先卸载正版、开启允许未知来源并放行受限设置」的社工绕过诱骗
* **活跃时间与地区**：2018 年（Android 9 引入 APK Signature Scheme v3）至 2026 年 12 月（AOSP 文档更新至 Android 17 / API level 37 新增 APK Signature Scheme v3.2 混合签名规范） · 全球 Android 生态 · 涵盖 v3（ID `0xf05368c0`、`proof-of-rotation` ID `0x3ba06f8c`）及 v3.2（ID `0x70e1c89f`、防剥离属性 `0xbf940529` / `0x9f06b79c`、`ML-DSA-65`/`ML-DSA-87`）全链路签名校验体系
* **涉事软件与样本**：Android APK Signing Block 签名体系与包管理器校验机制（`APK Signature Scheme v3`、`APK Signature Scheme v3.2`、`PackageManager.checkSignatures`、CTS 测试套件 `PkgInstallSignatureVerificationTest.java` 与 `HybridSignatureVerificationTest.java`）；攻击面涉及被拆包注入无障碍木马并以自签证书重打包的仿冒银行/政务/通讯 APK；本文档为 AOSP 官方签名规范与安全校验基线，未挂载单一在野恶意样本或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒安装包分发与“官方证书升级/安全更新”伪装接触

* **行为序列与强迫交互**：
  1. 攻击者将正版银行、政务或即时通讯应用 APK 拆包，植入恶意载荷（如无障碍劫持木马）后使用攻击者自签证书重新打包，生成与正版应用同包名、同图标的仿冒安装包。
  2. 攻击者通过短信链接、仿冒官网下载页或即时通讯群组向受害者投递该重打包 APK，谎称其为官方发布的紧急安全更新或签名证书升级包，诱导受害者下载安装以“覆盖升级”手机上原有的正版应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * （结合既有档案所述在野侧载诱骗模式）攻击者通过下载页、弹窗或客服消息向受害者宣称“官方紧急安全更新/证书升级，需手动下载安装最新安全包”。

#### 阶段 2：v3 密钥轮换谱系与 v3.2 后量子混合签名校验阻断恶意覆盖安装

* **行为序列与强迫交互**：
  1. 当受害者尝试安装重打包 APK 时，Android 安装器在 ZIP Central Directory 紧前方的 APK Signing Block 中执行严格签名校验（见下方官方校验流程图）：
     * **v3 签名校验（Android 9+，块 ID `0xf05368c0`）**：校验签署块大小字段一致且 ZIP EOCD 后无附加篡改数据；在匹配当前平台 `minSDK`–`maxSDK` 范围的唯一 `signer` 中，核验 `digests` 与 `signatures` 内的签名算法 ID 列表完全一致（防止签名剥离或增删），验证内容摘要与首个 X.509 证书公钥匹配；若存在密钥轮换，需验证 `0x3ba06f8c` 属性中的 `proof-of-rotation` 单向链表（自最老根证书起逐级由前序证书签名背书至当前终端证书，支持 `self-trusted-old-certs` 权限继承标记，且禁止多签发者或不同祖先收敛；Android 13+ 的 `PackageManager.checkSignatures` 原生识别该轮换血统并返回最新签名）。若 v3 校验失败，**严禁回退**至 v1/v2 校验，直接拒绝安装（`Reject APK`）。
     * **v3.2 后量子混合签名校验（Android 17 / API level 37+，块 ID `0x70e1c89f`）**：强制要求同一 `minSdkVersion`/`maxSdkVersion` 范围内包含**恰好两个签署者**——一个古典算法（RSA/ECDSA）与一个后量子算法（`ML-DSA-65` 或 `ML-DSA-87`），两者必须使用全新密钥且共享完全一致的前序 `proof-of-rotation` 签名血统；平台执行隐式轮换合并，将新古典密钥 `C_K1` 置为倒数第二节点、新后量子密钥 `PQC_K1` 置为当前身份节点，并校验两者的匹配内容摘要完全相同；在初期兼容过渡时，APK 需同时保留由基础古典密钥 `K0` 签署的 v3.0/v3.1 块（可临时授予 `K0` `ROLLBACK` 回滚能力，稳定后应移除），且向单签署者迁移时必须由原古典与 PQC 双方密钥共同背书。
     * **防签名剥离与降级校验（Stripping Protection）**：签名工具在 v3.0/v3.1 附加属性中写入混合防剥离属性——最小 SDK 属性（ID `0xbf940529`，值 `X`）与最大 SDK 属性（ID `0x9f06b79c`，值 `Y`）。若设备处于 `[X, Y]` 范围内，或 v3.0/v3.1 块中存在上述属性但 v3.2 块缺失/SDK 边界不匹配，系统直接判定为恶意剥离降级并拒绝安装。
  2. 由于重打包木马无法获得正版开发者的私钥，既无法伪造合法的 v3 `proof-of-rotation` 密钥轮换链，也无法通过 Android 17 v3.2 古典+PQC 混合血统与防剥离校验，系统安装器直接拦截覆盖安装并报签名冲突错误。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：AOSP 官方 APK 签名校验流程（v3 → v2 → v1 逐级判定与拒绝路径）](../assets/report_screenshots/p1_perm/source-android-com-3be7d2da8e_64d34bfb.png)

#### 阶段 3：诱导手动“先卸载正版、开启未知来源并放行受限设置”绕过校验

* **行为序列与强迫交互**：
  1. 面对密码学签名校验触发的覆盖安装失败，恶意下载页或远程引导客服立即弹出图文操作教程，将密码学不匹配伪装为“旧版缓存冲突/安全升级兼容步骤”。
  2. 攻击者诱导受害者先手动卸载手机上已安装的正版应用（彻底消除系统对既有签名血统与更新谱系的比对锚点），随后引导进入系统设置开启「允许安装未知应用（允许来自此来源的应用）」，完成侧载包全新安装，并进一步按教程放行 Android 13+「受限设置（Restricted Settings）」。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * （结合既有档案所述绕过引导话术）针对签名冲突阻断，恶意下载页或引导客服向受害者发送操作指引，诱导其“先卸载旧版正版 App、在设置中开启允许安装未知应用，再安装新包并放行受限设置”。

#### 阶段 4：侧载仿冒包接管应用入口并展开高危权限收割

* **行为序列与强迫交互**：
  1. 受害者卸载正版并完成重打包 APK 侧载后，仿冒应用以完全一致的名称、图标与界面风格接管用户日常使用入口。
  2. 木马随即在端内发起无障碍服务、通知读取或悬浮窗等高危权限诱导，窃取账号凭据、短信验证码或实施自动转账收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [APK Signature Scheme v3 | Android Open Source Project](https://source.android.com/docs/security/features/apksigning/v3)
  * [APK Signature Scheme v3.2 | Android Open Source Project](https://source.android.com/docs/security/features/apksigning/v3-2)
