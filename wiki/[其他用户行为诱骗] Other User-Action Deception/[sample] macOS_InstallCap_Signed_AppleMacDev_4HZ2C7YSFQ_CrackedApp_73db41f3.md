# [sample] macOS InstallCap 伪装破解版工具与可信签名滥用安装器样本（73db41f3）

* **攻击类型**：盗版破解软件诱饵投递 · 苹果开发者签名滥用与捆绑组件静默执行
* **活跃时间与地区**：2021-03-01（档案首次捕获日期） · 目标地域、感染规模与涉案损失未在公开样本档案中披露
* **涉事软件与样本**：伪装安装包 `InstallCap_Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.zip`（49,881,417 字节，含 `Little_Snitch_501__Pre-Cracked_For_Mac_CrackzSoft.app`；家族档案亦关联 `Paragon NTFS` 伪装变体） · 恶意/PUP 家族 `InstallCap` · 关联签名记录 `Mac Developer: Johan Wennberg (4HZ2C7YSFQ)`（`signing_id=com.installcapital.www`，关联 `ocsp[.]apple[.]com/ocsp-wwdr010`） · 内嵌 Mono 组件 `Installer.exe`、`Xamarin.Mac.dll`、`mscorlib.dll`、`System.dll`、`System.Json.dll` · 样本 SHA-256：`73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/InstallCap_73db41f31814_InstallCap.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/InstallCap_73db41f31814c1a7.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以热门付费软件破解版名义在第三方站点分发

* **行为序列与强迫交互**：
  1. 攻击者以 macOS 热门防火墙 `Little Snitch 5.0.1`（及同家族档案提及的 `Paragon NTFS`）预破解安装包作为诱饵，在盗版破解渠道包装分发，吸引追求免费商业工具的用户下载打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：滥用个人 Apple 开发者证书绕过信任阻断

* **行为序列与强迫交互**：
  1. 安装器入口二进制携带 `Mac Developer: Johan Wennberg (4HZ2C7YSFQ)` 真实开发者证书与 `com.installcapital.www` 签名标识，尽管证书主体与所冒充的商业软件品牌毫无关联，仍可凭合法签名获取 Gatekeeper 信任放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：弹出原生模态确认框并拉起托管安装逻辑

* **行为序列与强迫交互**：
  1. 程序启动后调用原生 `NSAlert` 触发模态对话框交互，随后借助 Xamarin/Mono 运行时加载内嵌的 `.NET` 程序集 `Installer.exe`（具体对话框提示正文未从 Mach-O 符号层导出）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 静态字符串未保留逐字弹窗文案；同家族破解安装器惯常在模态框中以需要完成破解安装或激活为由引导用户点击确认或输入授权。

#### 阶段 4：后台执行安装指令与部署捆绑组件

* **行为序列与强迫交互**：
  1. 主引导层具备系统命令执行（`_system`、`_execve`）、动态库加载、目录落盘及外部链接拉起能力，配合 `Mono` 反射调用执行 `Installer.exe` 内部代码以安装潜在广告软件或推广组件（部分归档记录提及钥匙串及密码标签，但已提取的子程序集仅见标准框架引用）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **重型跨平台打包与成分背离**：归档解包共 19 个成员（49,881,417 字节），采用 `Xamarin.Mac/Mono` 运行时构建（入口 Mach-O 包含 34,704 个符号并通过 CLR 接口加载 `MonoBundle` 中的多个 Windows PE 格式程序集），与正版原生 `Little Snitch` 软件架构存在显著差异，利用庞大运行库稀释恶意代码占比。
* **签名一致性冲突与逻辑边界**：个人开发者证书主体（`4HZ2C7YSFQ` / `com.installcapital.www`）与商业软件品牌严重错配；此外，核心安装逻辑封装于未反编译的 `Installer.exe` C# 字节码内，且独立提取的 `.dll` 组件仅显示常规 `Security.framework` 与 `SecKeyChain` 标准绑定符号，具体弹窗正文与投放载荷清单仍待 C# 层逆向或动态运行补证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · SHA-256：`73db41f31814c1a73548d0f1eefe03aaa789f09dc9a40279d64cca2dfb0e9817`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/InstallCap_73db41f31814_InstallCap.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/InstallCap_73db41f31814c1a7.zip`
