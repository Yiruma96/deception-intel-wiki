# [sample] 合法 DigiCert 签名武器化 ConnectWise ScreenConnect MSI 样本分析（4c5ee2ea）

* **攻击类型**：商业远控工具（RMM）滥用 / 高危权限诱导（假冒报税/PDF 文档预览或技术支持诱饵 + 携带合法 DigiCert 代码签名的 ConnectWise ScreenConnect MSI 预配置中继接管）
* **活跃时间与地区**：2026-12-04（MalwareBazaar 首次捕获，与前日变体 `ec51b84f` 完全同构）· 具体国家/地区、发案数、感染量与涉案金额原文未披露
* **涉事软件与样本**：滥用商业远控软件 `ConnectWise ScreenConnect`（`ScreenConnect Software`，恶意归类 `ScreenConnect-RMM-Abuse`）；体积 `10,260,480` 字节（OLE/MSI 复合文档）；签名证书携带完整有效的 `DigiCert` 商业代码签名链（`DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1`、`DigiCert Trusted Root G4`，校验端点 `ocsp.digicert.com`、`crl3.digicert.com`、`crl4.digicert.com`）；预配置中继服务器 `instance-mk7wh3-relay.screenconnect.com:443`（参数 `e=Access&y=Guest`）；实样 SHA-256 `4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9`（关联加密归档 ZIP SHA-256 `d9096e69b27e5a26033ee6cd0891a310409b229b95920d4056e53cf7b1c78329`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ScreenConnect-RMM-Abuse_4c5ee2ea8c44_4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ScreenConnect-RMM-Abuse_4c5ee2ea8c449438.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：税务文档预览或带外客服技术协助引流

* **行为序列与强迫交互**：
  1. 攻击者以报税季假冒 IRS 税务文档预览、PDF 阅读器修复或带外 IT/客服远程技术协助为借口，引导受害者在 Windows 终端下载并启动预配置的 `ConnectWise ScreenConnect` MSI 安装包。

![阶段 1 实景（同序列带外远程协助引导机制参照）：Windows Quick Assist「Get help」窗口，展示以远程技术支持为名引导受害者交出屏幕查看与设备控制权（Let someone you trust view your screen or take control of your PC）的典型交互入口](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 税务文档/客服协助诱饵】**
> * 借助报税文档预览、PDF 查看或带外客服电话指引场景，诱骗受害者下载并运行预配置租户参数的 `ScreenConnect` MSI 安装包。（原文未披露具体页面逐字话术）

#### 阶段 2：合法 DigiCert 代码签名绕过拦截与 UAC 放行

* **行为序列与强迫交互**：
  1. 该 MSI 安装包携带真实有效的 DigiCert 商业代码签名证书链，因此在下载及双击执行时能够无告警绕过 Windows Defender SmartScreen 与常规杀软静态查杀。
  2. 系统弹出 User Account Control (UAC) 提权确认窗口时，显示为已验证合法发布者签名（`Verified publisher`），不触发未知发布者高危黄牌警告，诱导受害者轻信点击「Yes」放行系统级服务安装。

![阶段 2 实景（同序列 Windows 11 合法厂商签名 UAC 确认弹窗参照）：安全桌面弹出蓝白标题栏 User Account Control 窗口，询问「Do you want to allow this app to make changes to your device?」，显示 Verified publisher 已验证发布者与 Yes / No 按钮](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外弹窗话术。

#### 阶段 3：WiX CustomAction 静默安装并注册攻击者中继实例

* **行为序列与强迫交互**：
  1. `msiexec.exe` 触发 MSI 内部的托管自定义动作（`SfxCA.dll` 与 `zzzzInvokeManagedCustomActionOutOfProcW`），静默部署 `ConnectWise ScreenConnect` 客户端服务。
  2. 客户端读取安装包内预置的实例中继参数（`?e=Access&y=Guest&h=instance-mk7wh3-relay.screenconnect.com&p=443&k=...`），直接将受害终端注册至攻击者租户实例。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：永久交互式远程桌面接管与后续利用

* **行为序列与强迫交互**：
  1. 受害终端通过 443 端口建立与 `instance-mk7wh3-relay.screenconnect.com` 的加密中继长连接，并附带预设公钥校验信息。
  2. 攻击者在 ScreenConnect 控制面板中获得持久化交互式访问权限（`e=Access`），可随时执行桌面控屏、文件双向传输、远程命令行执行及后续横向渗透或勒索部署。

![阶段 4 实景（同序列商业 RMM 远程运维控制台机制参照，非 ScreenConnect 专属面板）：以 SimpleHelp 6.0 技师控制台展示商业 RMM 客户端上线后开放的设备列表、实时屏幕查看（Status: In Use）、文件传输与远控接管能力](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地 MSI 容器与 DigiCert 代码签名实证**：
  * 样本 SHA-256 为 `4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9`，文件体积 `10,260,480` 字节，魔数 `d0cf11e0a1b11ae1` 确认为标准 OLE/MSI 复合文档。
  * 二进制携带完整 DigiCert 签名证书链，包含 `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` 与 `DigiCert Trusted Root G4`，内置标准证书吊销与状态校验地址 `ocsp.digicert.com`、`crl3.digicert.com`、`crl4.digicert.com`。
  * 静态特征命中 `ScreenConnect Software`、`ConnectWise`、`SfxCA.dll`、`zzzzInvokeManagedCustomActionOutOfProcW` 等托管自定义动作与 WiX 安装封装特征。
* **实测提取的预配置攻击者中继实例参数**：
  * 从 MSI 二进制流中直接提取到预置的 ScreenConnect 访问模式、租户中继域名、端口及 RSA 公钥配置片段：
```xml
PARAMETERS?e=Access&y=Guest&h=instance-mk7wh3-relay.screenconnect.com&p=443&k=BgIAAACkAABSU0ExAAgAAAEAAQAllAqWTy9j1gBWObxUVIZPvgxztbW%2bokJKPQDbduZFq...
```
```xml
<value>?h=instance-mk7wh3-relay.screenconnect.com&amp;p=443&amp;k=BgIAAACkAABSU0ExAAgAAAEAAQAllAqWTy9j1gBWObxUVIZPvgxztbW%2bokJKP...</value>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 MalwareBazaar 实时捕获样本的本地深度逆向档案，未另附独立外部网页报告链接（关联上下文为报税季假冒税务文档预览诱装 ScreenConnect 远控的同类攻击事件）。
* **真实下载样本**：
  * 家族/来源：`ScreenConnect-RMM-Abuse`（MalwareBazaar 实时捕获）
  * 实测 SHA-256：`4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9`（归档 ZIP SHA-256：`d9096e69b27e5a26033ee6cd0891a310409b229b95920d4056e53cf7b1c78329`）
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/ScreenConnect-RMM-Abuse_4c5ee2ea8c44_4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/ScreenConnect-RMM-Abuse_4c5ee2ea8c449438.msi`
