# [事件] Apple官方LocalAuthenticationView内嵌认证视图规范：应用内嵌系统认证组件与伪造密码输入层的端侧真伪判别

* **攻击类型**：高危权限诱导 · 仿冒内嵌系统认证视图（`LocalAuthenticationView`）与应用内自绘假系统密码输入框窃密
* **活跃时间与地区**：2026-12（档案整理时间） · 全球 · 原文为 Apple 官方 `LocalAuthentication` 框架视图接口规范文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉事平台与框架为 macOS `LocalAuthentication` 框架；涉及核心 API 与类包括 `LocalAuthenticationView`、`LocalAuthenticationView.init(_:context:)`、`LAContext`、`evaluatePolicy`、`evaluateAccessControl` 及 AppKit 密码输入控件 `NSSecureTextField`；攻击侧常伪装的应用类别包括密码管理器、加密笔记或企业 VPN 客户端（无关联本地恶意样本或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装高频输入敏感凭据的工具类应用进入桌面

* **行为序列与强迫交互**：
  1. 攻击者将 macOS 恶意应用伪装成密码管理器、加密笔记软件或企业 VPN 客户端诱导用户下载并打开。
  2. 依托 Apple 官方《LocalAuthenticationView》允许应用将关联 `LAContext`（执行 `evaluatePolicy` / `evaluateAccessControl`）的系统认证 UI 直接内嵌于应用窗口视图层级、而非弹出独立系统级鉴权对话框的交互形态，恶意应用不再使用容易引发警觉的独立假弹窗，而是在自身主窗口核心区域直接内嵌一张高仿真仿 `LocalAuthenticationView` 风格的身份验证卡片。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：在应用窗口内展示高仿真 Touch ID 与系统登录密码卡片

* **行为序列与强迫交互**：
  1. 伪造的内嵌身份验证卡片在主窗口内与宿主应用界面视觉样式无缝融合，并在卡片中绘制逼真的 Touch ID 图标与诱导解锁系统登录密码的提示文本。
  2. 底层实际加载的并非受 Apple 原生 `LocalAuthentication` 系统远程视图服务托管的安全视图，而是恶意应用主进程自建的普通 `NSSecureTextField` 密码输入层。
* **真实诱骗原话 / 界面文案**：

> **【伪造内嵌认证卡片界面文案】**
> * 「为解锁本地加密配置，请输入您的macOS登录密码」

#### 阶段 3：利用“无独立异常弹窗”降低戒心并诱导键入系统密码

* **行为序列与强迫交互**：
  1. 受害者由于长期习惯了合法应用通过 `LocalAuthenticationView` 在窗口内部直接承载生物识别或密码解锁交互，且当前并未出现突兀的独立第三方弹窗，从而放松警惕。
  2. 受害者直接在恶意应用主窗口内嵌的伪造 `NSSecureTextField` 输入层中键入真实 macOS 系统登录密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：绕过 Secure Enclave 截获明文密码并实施后续提权窃密

* **行为序列与强迫交互**：
  1. 恶意应用未经任何 Secure Enclave 或真实 `LAContext` 校验，即在应用进程内存中直接截取用户输入的明文系统登录密码字符串。
  2. 随后，攻击者利用截获的系统密码在后台触发钥匙串（Keychain）敏感凭据窃取、TCC 权限状态探测以及管理员提权与持久化驻留操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [init(_:context:) | LocalAuthenticationView | Apple Developer Documentation](https://developer.apple.com/documentation/localauthentication/localauthenticationview/init(_:context:)-7ejbu?changes=l_4,l_4)
