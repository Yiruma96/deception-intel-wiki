# [事件] macOS系统创意应用iCloud特权通道绕过TCC隐私保护（Wojciech）

* **攻击类型**：隐私保护绕过 · 受信任应用代码注入与降级滥用（静默绕过 TCC 授权交互）
* **活跃时间与地区**：2021年—2023年3月4日（最初披露于首尔 TyphoonCon 会议，2023年3月公开全文技术细节） · 全球 macOS 终端
* **涉事软件与样本**：苹果官方创意应用 `GarageBand`（`F3LWYJ7GM7.com.apple.garageband10`）与 `iMovie`（`com.apple.iMovieApp`）；系统私有 XPC 服务 `/System/Library/PrivateFrameworks/AOSKit.framework/Versions/A/XPCServices/com.apple.iCloudHelper.xpc`；关键权限声明 `com.apple.private.icloud-account-access`、`com.apple.private.security.clear-library-validation`；关联漏洞 `CVE-2021-30654`、`CVE-2021-30757`、`CVE-2022-32877`、`CVE-2022-32896`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标宿主筛选与私有 iCloud 权限映射

* **行为序列与强迫交互**：
  1. 恶意载荷在受害者 macOS 终端以普通用户权限落地后，规避直接访问本地受 TCC 保护的通讯录、日历、提醒事项与定位数据（直接读取会触发显式 TCC 隐私弹窗引起用户警觉）。
  2. 攻击者将目标转向负责同步云端数据的系统私有服务 `com.apple.iCloudHelper.xpc`，并定位本机持有 `com.apple.private.icloud-account-access` 私有权限声明且存在代码注入条件的苹果官方应用——`GarageBand` 与 `iMovie`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默绕过，无本地 TCC 授权弹窗）。

#### 阶段 2：向受信任苹果官方创意应用注入代码

* **行为序列与强迫交互**：
  1. **GarageBand 路径（`CVE-2021-30654`）**：该应用同时声明了 `com.apple.private.icloud-account-access` 与解除库校验的 `com.apple.private.security.clear-library-validation`，并引用多个 `@rpath` 框架（如 `MAGUI.framework`、`MAMachineLearning.framework`、`MAMusicAnalysis.framework`），攻击者借助动态库代理在受信任进程上下文内加载自定义代码。
  2. **iMovie 路径（`CVE-2021-30757`）**：从 App Store 下载的旧版 iMovie 未启用硬化运行时（Hardened Runtime），且允许通过环境变量注入动态库；攻击者将应用包与 `com.apple.iCloudHelper.xpc` 复制至临时可写目录后，利用动态库注入在其特权进程身份下执行代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默执行，未触发用户界面交互）。

#### 阶段 3：伪装特权客户端与 iCloud XPC 助手通信获取云端令牌

* **行为序列与强迫交互**：
  1. 注入代码在宿主应用进程上下文中连接 `com.apple.iCloudHelper` XPC 服务；服务端通过 `+[AOSAgentServer validateClientWithPid:auditToken:andIdentifier:]` 校验调用方是否具备合法签名的 `com.apple.private.icloud-account-access` 布尔权限声明。
  2. 由于请求源自被注入的苹果官方签名应用进程，服务端校验放行并返回归档化的 iCloud 账号认证令牌集合，全程绕过本地钥匙串拦截与 TCC 隐私弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（XPC 通道静默返回凭据，无系统弹窗提示）。

#### 阶段 4：滥用 iCloud 令牌免 TCC 弹窗拉取云端高敏隐私数据

* **行为序列与强迫交互**：
  1. 攻击者提取响应中对应于本地钥匙串 `Local Items` 存储的各类 iCloud 令牌（如 `com.apple.account.AppleAccount.find-my-iphone-app-token`、`cloudkit-token`、`maps-token`、`DeviceLocator.*` 等）。
  2. 借助这些令牌直接向苹果 iCloud 云端接口发起请求，在零本地 TCC 授权弹窗的前提下窃取与 iCloud 同步的设备实时定位（Find My）、通讯录、日历及提醒事项等高敏个人隐私数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：macOS 钥匙串 Local Items 中存储的 AppleAccount 与 DeviceLocator 系列 iCloud 认证令牌清单](../../assets/report_screenshots/p1_perm/wojciechregula-blog-1f4d51b957_d1aa4965.png)

#### 阶段 5：降级回放攻击与内核级吊销对抗

* **行为序列与强迫交互**：
  1. 在苹果针对 `CVE-2021-30654` 与 `CVE-2021-30757` 移除新版 GarageBand 的 iCloud 私有权限并修复 iMovie 后，研究员证实仍可将旧版带合法苹果签名的脆弱应用包重新释放至已打补丁的系统上，实施降级重放（`CVE-2022-32877`、`CVE-2022-32896`）。
  2. 苹果最终在内核扩展 `AppleMobileFileIntegrity.kext` 的 `postValidation` 校验逻辑中将存在缺陷的旧版应用标识与权限组合纳入拒绝名单，彻底封堵签名降级复用链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **XPC 权限校验边界**：`com.apple.iCloudHelper.xpc` 服务端本身已正确校验证书签名与 `com.apple.private.icloud-account-access` 私有权限，但信任链薄弱环节出现在持有该权限却缺乏硬化运行时或显式放宽库校验（`com.apple.private.security.clear-library-validation`）的官方应用上。
* **双路径代码注入与降级复现特征**：一类利用 `@rpath` 框架加载机制配合关闭库校验进行动态库代理（GarageBand）；另一类利用未开启 Hardened Runtime 的 App Store 官方二进制容忍环境变量注入（iMovie）。由于历史版本保留有效苹果签名，单纯升级新版应用无法阻止攻击者自带旧版应用触发降级利用。
* **AMFI 拒绝名单防御机制**：苹果在 `AppleMobileFileIntegrity.kext` 的 `postValidation` 阶段新增针对 `com.apple.garageband10`（同时携带 `com.apple.private.icloud-account-access` 声明时）及 `com.apple.iMovieApp` 等应用标识的运行时阻断策略，从操作系统底层消除已签名旧版本的重放面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wojciech Reguła (2023-03-04) — Bypass TCC via iCloud](https://wojciechregula.blog/post/bypass-tcc-via-icloud)
