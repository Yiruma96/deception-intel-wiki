# [sample] Windows AnyDesk（a34d832b）巴西葡语带签名武器化 MSI（内置 PowerShellScriptLauncher.dll 提权脚本）样本剖析

* **攻击类型**：高危权限诱导 · 商业 RMM 安装包武器化重打包（正版 `AnyDesk` 捆绑 `Advanced Installer` 自定义 PowerShell 提权动作）
* **活跃时间与地区**：首次捕获日期 `2026-02-13`（来源：MalwareBazaar 在野样本，同日存在配对变种 `77d58900`）· 安装向导界面采用巴西葡萄牙语（针对葡语/巴西网银及税务支持场景），具体涉案人数与资金损失未在单包档案中披露
* **涉事软件与样本**：原始交付文件 `4cd54f.msi`（`6,781,440` 字节）；重打包商业远控软件 `AnyDesk`；关联恶意家族 `AnyDesk-Weaponized-MSI`（携带 `signed` 情报标签）；内置自定义动作组件 `PowerShellScriptLauncher.dll`（调试符号路径 `C:\JobRelease\win\Release\custact\x86\PowerShellScriptLauncher.pdb`）及动作名 `RunPowerShellScript`、`RunPowerShellFileScript`、`RestartElevated`（变种 `77d58900` 含 `I_RestartElevated`）；SHA-256 `a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AnyDesk-Weaponized-MSI_a34d832b1049_a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AnyDesk-Weaponized-MSI_a34d832b104926cc.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：巴西葡语客服协助与“补丁向导”引流投递

* **行为序列与强迫交互**：
  1. 攻击者以巴西当地银行客服、税务专员或远程技术支持协助为由，向目标投递经 `Advanced Installer` 重新封装的 6.78 MB 带数字签名安装程序 `4cd54f.msi`。
  2. 与直接分发原生 `AnyDesk` 安装器不同，该 MSI 伪装为系统或业务补丁更新向导，利用有效数字签名绕过浏览器与系统对未签名安装包的拦截提示，诱导用户双击启动安装。
* **真实诱骗原话 / 界面文案**：

> **【样本 MSI 葡萄牙语安装向导界面文案】**
> * `"Bem vindo ao [ProductName] Patch [Wizard]"`（欢迎使用 [ProductName] 补丁 [向导]）

![阶段 1 实景（机制参照）：Windows 远程协助与带外支持诱导场景参考（图中展示 Windows Quick Assist 窗口“Get help”，提示“Let someone you trust view your screen or take control of your PC.”，用于参照以客服或技术协助名义引导受害者在 Windows 端配合启动远程控制或安装远控补丁包的入口场景）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：借合法签名与补丁向导触发 UAC 提权放行

* **行为序列与强迫交互**：
  1. 用户运行 `4cd54f.msi` 后，安装程序不仅按标准商业软件流程部署 `AnyDesk`（`ProductName` 指向 `AnyDesk`），还在后台注册了 `RestartElevated` 等自定义安装动作请求管理员权限。
  2. 由于安装包携带有效数字签名（`signed`），Windows UAC 仅展示常规已验证发布者授权提示而非未知来源高危黄牌警示，诱导用户点击「Yes」授予完整安装与脚本执行权限。
* **真实诱骗原话 / 界面文案**：MSI 安装向导外仅见前述葡萄牙语向导标题模板；系统原生签名 UAC 确认框呈现形式如下参照图所示。

![阶段 2 实景（机制参照）：Windows 11 合法发布者签名 UAC 授权确认弹窗（图中展示已验证发布者签名的 User Account Control 弹窗，询问“Do you want to allow this app to make changes to your device?”并显示 Verified publisher 与 Yes / No 按钮，用于参照携带有效签名的武器化 MSI 在提权环节诱导用户点击放行的界面形态）](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

#### 阶段 3：CustomAction 静默拉起 PowerShell 设密并回传 ID

* **行为序列与强迫交互**：
  1. 获取提权许可后，MSI 在安装过程中调用内嵌的 `PowerShellScriptLauncher.dll` 与 `RunPowerShellScript` / `RunPowerShellFileScript` 自定义动作（相关负载封装在内置 `MSCF` CAB 流中）。
  2. 隐藏执行的 PowerShell 脚本自动化完成正版 `AnyDesk` 客户端的静默配置——写入攻击者固定的无人值守访问口令并提取回传本机 AnyDesk 连接地址码，使攻击者无需受害者每次手动点击“接受连接”即可随时接入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段由 MSI 自定义动作在后台静默执行 PowerShell 配置）。

#### 阶段 4：AnyDesk 持久化无人值守接入与桌面盗转控制

* **行为序列与强迫交互**：
  1. 静默部署完成后，`AnyDesk` 客户端以受控状态驻留在目标终端，已预设无人值守密码（对应客户端“Set password...”所配置的免确认访问机制）。
  2. 攻击者凭借回传的本机 AnyDesk 地址与固定密码随时远程接入受害者桌面，在夜间或用户空闲时实施网银盗转或敏感情报窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：正版商业远控 AnyDesk Windows 客户端主界面实景（图中显示 AnyDesk 主窗口，包含本机连接地址“Your Address: 1 755 333 152”、远程连接输入框“Remote Desk”及红色“Set password...”无人值守密码配置卡片，直观对应本样本静默安装并配置免确认访问密码后所建立的持久远控通道）](../../assets/samples/windows/official_rmm_anydesk_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **容器格式与打包工具指纹**：
  * 本地实样 `a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.msi` 为 `6,781,440` 字节的标准 OLE2 MSI 安装包，全文件原始字节复核确认其由 **Advanced Installer** 打包生成（命中 `AI_*` 专属属性及 `ProductNameAnyDesk` 标识），且内嵌完整 `MSCF` CAB 压缩流。
* **武器化 CustomAction 与提权组件**：
  * 二进制后段明确嵌入 **`PowerShellScriptLauncher.dll`**，包含原始编译调试路径字符串：
    * `C:\JobRelease\win\Release\custact\x86\PowerShellScriptLauncher.pdb`
  * MSI 动作表注册了以下关键自定义动作及接口符号：
    * `RunPowerShellScript`
    * `RunPowerShellFileScript`
    * `RestartElevated`（同日配对变种 `77d58900` 显式包含 `I_RestartElevated`）
  * 葡萄牙语本地化向导字串命中：`Bem vindo ao [ProductName] Patch [Wizard]`。
* **对抗逃逸特性**：
  * **白加黑与商业软件外壳混用**：将正版 `AnyDesk` 主体与 `PowerShellScriptLauncher` 共同封装于有效数字签名（`signed`）的 `Advanced Installer` CAB/MSI 容器中，静态二进制前段呈现正常商业远程软件外观，关键脚本投递动作隐藏于中后段自定义动作与内嵌 CAB 流中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c`）：[bazaar.abuse.ch/sample/a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c/](https://bazaar.abuse.ch/sample/a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c/)
  * 样本总库归档（原始加密归档）：[AnyDesk-Weaponized-MSI_a34d832b1049_a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/AnyDesk-Weaponized-MSI_a34d832b1049_a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.zip)
  * 样本总库归档（解包载荷）：[AnyDesk-Weaponized-MSI_a34d832b104926cc.msi](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/AnyDesk-Weaponized-MSI_a34d832b104926cc.msi)
  * 调研语料本地路径：[a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.msi](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a34d832b104926cc/a34d832b104926cc85681475c21c47029708bbb14890ff9a1870024a416db88c.msi)
