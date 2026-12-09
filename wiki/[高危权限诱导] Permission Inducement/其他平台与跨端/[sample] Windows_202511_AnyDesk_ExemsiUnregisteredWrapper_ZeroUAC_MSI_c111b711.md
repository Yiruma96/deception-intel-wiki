# [sample] Windows 2025-11 AnyDesk 未注册 exemsi 二次封装无提权请求 MSI 2.msi（普通权限静默部署实样）

* **攻击类型**：高危权限诱导 · 商业远程监控与管理（RMM）工具滥用（第三方 EXE-to-MSI 包装器二次封装并禁用提权请求）
* **活跃时间与地区**：2025-11-08 首次捕获（MalwareBazaar 在野样本池） · 活跃地区、发案数与涉案金额未在单包样本档案中披露
* **涉事软件与样本**：滥用商业远程桌面软件 `AnyDesk`；二次封装工具 `MSI Wrapper from www[.]exemsi[.]com 0[.]7[.]0[.]7`（未注册试用版标识 `Anydesk - UNREGISTERED`）；原始样本名 `2.msi`（`4,063,232` 字节，OLE2/MSI 格式，魔数 `d0cf11e0a1b11ae1`）；情报标签 `AnyDesk, msi`；内嵌包装属性 `BZ.WRAPPED_APPID = AnyDesk`、`BZ.COMPANYNAME = EXEMSI.COM`、`BZ.BASENAME = 1.exe`、`BZ.ELEVATE_EXECUTABLE = never`；调试路径残留 `C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions.pdb`；SHA-256 `c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AnyDesk-ExemsiWrapper-MSI_c111b711e6e5_c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AnyDesk-ExemsiWrapper-MSI_c111b711e6e58fb9.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：绕过裸 EXE 拦截投递二次封装 MSI

* **行为序列与强迫交互**：
  1. 为规避企业邮件网关或浏览器策略对直接传输 `.exe` 可执行文件（如裸 `AnyDesk.exe`）的拦截，攻击者使用免费未注册版第三方转换器 `MSI Wrapper`（`exemsi.com 0.7.0.7`）将内嵌可执行文件 `1.exe` 重新打包为 `2.msi`。
  2. 攻击者借远程技术协助或业务支持名义将 `2.msi` 投递给目标 Windows 用户并引导运行。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或带外沟通的具体逐字话术。

![阶段 1 实景（机制参照）：Windows 端带外远程技术协助引导场景参照（画面为 Windows Quick Assist 窗口「Get help」，说明 "Let someone you trust view your screen or take control of your PC."，含「Security code from assistant」输入框与「Submit」按钮，参照远程支持社工诱导的前置交互场景）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：配置禁用提权请求以减少交互阻力

* **行为序列与强迫交互**：
  1. 受害者双击启动 `2.msi` 后，MSI 封装器读取内部属性 `BZ.ELEVATE_EXECUTABLE = never`（按技术语义配置为不主动请求 UAC 提权，而是以当前普通用户权限拉起内嵌 `1.exe`，而非绕过系统 UAC 防护机制）。
  2. 若二次封装体或后续脚本在特定场景下请求管理员权限，由于外层包装器未携带可信数字签名，系统将弹出黄色「未知发布者」UAC 警告弹窗，攻击者则需在带外通话中诱导受害者点击「Yes」放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段定制化弹窗提示话术。

![阶段 2 实景（机制参照）：Windows 11 用户账户控制（UAC）未知发布者警告弹窗参照（画面显示黄色标题栏提示 "Do you want to allow this app from an unknown publisher to make changes to your device?"，"Publisher: Unknown"，含管理员凭据输入框及 Yes / No 按钮，对照无有效签名包装器或脚本请求提权时的系统提示形态）](../../assets/samples/windows/ref_official_win11_uac_unsigned_warning.png)

#### 阶段 3：静默拉起内嵌载荷并部署 AnyDesk 客户端

* **行为序列与强迫交互**：
  1. MSI 封装器释放并执行内置的 `1.exe`（`BZ.WRAPPED_APPID = AnyDesk`），在用户感知极低的交互下完成 AnyDesk 客户端安装。
  2. 原始分析记录提及安装过程中配合 `ARPNOREPAIR`、`ARPNOMODIFY` 与 `Hidden` 属性隐藏控制面板卸载/修改入口（注：本地静态字符串基础提取未见该三项属性明文，且内层 `1.exe` 载荷未作独立解包验证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：建立持久化远控与无人值守访问

* **行为序列与强迫交互**：
  1. 受害主机上线后，攻击者通过引导配置无人值守访问密码或获取本机连接 ID，建立持续的桌面接管通道。
  2. 攻击者随即借助 AnyDesk 通道开展文件窃取、凭证搜集或内网横向渗透。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：正版 AnyDesk 6.3 Windows 客户端主界面参照（画面显示左侧「Your Address」本机连接 ID `1 755 333 152`、右侧「Remote Desk」输入区与绿色「Connect」按钮，以及下方红色「Set password...」无人值守访问密码设置卡片，参照部署完成后远程连接与持久化密码设置的实际界面）](../../assets/samples/windows/official_rmm_anydesk_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **包装器指纹与文件结构**：
  * 文件格式为 Windows Installer 复合文档（OLE2/MSI），文件头魔数 `d0cf11e0a1b11ae1`，总大小 `4,063,232` 字节；本地基础证书提取为空（未发现有效数字签名）。
  * 产品标识字符串明确暴露免费未注册打包器指纹：
    ```text
    ProductName = Anydesk - UNREGISTERED - Wrapped using MSI Wrapper from www[.]exemsi[.]com
    Anydesk - UNREGISTERED - Wrapped using MSI Wrapper from www[.]exemsi[.]com 0[.]7[.]0[.]7
    ```
* **关键 MSI 封装配置属性与调试残留**：
  * 内部属性表明文包含包装控制键值：
    ```text
    BZ.WRAPPED_APPID = AnyDesk
    BZ.COMPANYNAME = EXEMSI.COM
    BZ.BASENAME = 1.exe
    BZ.ELEVATE_EXECUTABLE = never
    ```
  * 二进制内残留封装器自定义动作模块调试路径：`C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions[.]pdb`。
  * 静态边界说明：本地磁盘静态检测可明确锁定 `exemsi.com` 未注册包装器封装 AnyDesk 及 `BZ.ELEVATE_EXECUTABLE=never` 静默降权配置，内层 `1.exe` 具体行为及外层签名需动态或二次解包核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇源自 MalwareBazaar 捕获样本之本地静态逆向与归档分析；关联背景事件参见同目录档案 `[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（首次捕获日期：`2025-11-08`；情报标签：`AnyDesk, msi`；SHA-256：`c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc`）
  * 样本总库归档路径：[AnyDesk-ExemsiWrapper-MSI_c111b711e6e5.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AnyDesk-ExemsiWrapper-MSI_c111b711e6e5_c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.zip)
  * 样本总库载荷路径：[AnyDesk-ExemsiWrapper-MSI_c111b711e6e58fb9.msi](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AnyDesk-ExemsiWrapper-MSI_c111b711e6e58fb9.msi)
  * 语料库解压路径：[c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c111b711e6e58fb9/c111b711e6e58fb95388edba3219c684580265d37d7be96b36299640a2dabbfc.msi)
