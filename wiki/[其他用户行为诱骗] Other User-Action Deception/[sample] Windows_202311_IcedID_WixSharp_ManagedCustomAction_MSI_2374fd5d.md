# [sample] Windows 2023-11 IcedID WixSharp 托管自定义动作安装包 build-100.msi（wxWidgets 组件伪装与进程外 .NET CustomAction 实样）

* **攻击类型**：其他用户行为诱骗（恶意 MSI 安装包伪装与 WixSharp 托管自定义动作隐藏执行 · Execution / Defense Evasion） · 借 `.msi` 软件更新安装包外观诱导双击运行，利用 `WixSharp` 进程外 .NET 自定义动作封装恶意执行链，并混入合法 `wxWidgets` GUI 组件库稀释静态特征
* **活跃时间与地区**：2023-11-29（MalwareBazaar 首次捕获时间） · 面向 Windows 企业及软件终端用户；具体波及国家、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **载体文件名与数据库属性**：`build-100.msi`（Windows Installer OLE2 复合安装包，体积 `2,134,016` 字节）；内部表项设定 `ProductName`=`update_671235`、`Manufacturer`=`6765`、`ProductVersion`=`1.0.0.0`、`ProductCode`=`{02C6E29E-995C-4F09-890C-8FBD7C9B4E2B}`、`UpgradeCode`=`{4C024A6E-E337-4F83-B952-B40E4C6C3DE0}`、内嵌机柜 `#update_671235_.cab`
  * **自定义动作与混淆组件**：内嵌 `WixSharp.dll`、`CustomAction.config`、`test.old.cs.dll`（入口 `test.old.cs!Test.CustomActions.MyAction`）、`Microsoft.Deployment.WindowsInstaller.CustomActionProxy`（关联路径 `C:\agent\_work\8\s\build\ship\x64\SfxCA.pdb`）及进程外调用入口 `zzzzInvokeManagedCustomActionOutOfProcW`；同包混入大量 `wxWidgets 3.1.3` 组件符号（含 `wxCalendarCtrl`、`wxInfoBar`、`wxbase313ud_vc_x64_custom.dll` 等）
  * **恶意家族**：`IcedID-WixSharp-MSI`（MalwareBazaar 情报标签：`IcedID, msi`）
  * **SHA-256**：`2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399`（加密归档包 ZIP SHA-256：`3e324dd607dfd40d85d82eab3cfd52f92041ec16b69609e95cb2e79f4581ddcd`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/IcedID-WixSharp-MSI_2374fd5d049c_2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/IcedID-WixSharp-MSI_2374fd5d049c1b8f.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：软件构建/更新安装包伪装投递

* **行为序列与强迫交互**：
  1. 攻击者在微软严控 Office 宏与高危脚本载体后，将投递格式切换为命名呈软件构建风格的 Windows 安装包 `build-100.msi`（约 `2.13 MB`）。
  2. 安装包 Summary 属性与产品表项统一填报为 `update_671235` 软件更新数据库，利用常规系统安装界面降低受众戒心并诱导双击运行。
* **真实诱骗原话 / 界面文案**：

> **【MSI 数据库交付文件名与 Summary 描述字段（本地样本实测提取）】**
> * 原始交付文件名：`"build-100.msi"`
> * 内部产品名称与描述文本：`"update_671235"` / `"This installer database contains the logic and data required to install update_671235."`（英语：“此安装程序数据库包含安装 update_671235 所需的逻辑与数据。”）

#### 阶段 2：安装序列拉起 WixSharp 进程外托管动作

* **行为序列与强迫交互**：
  1. 受害者双击运行安装包后，Windows 安装服务（`msiexec.exe`）按安装序列解析 `CustomAction` 表项并调度执行名为 `MyAction` 的托管自定义动作。
  2. 安装器借助开源 WixSharp / DTF 框架（`WixSharp.dll` 与 `Microsoft.Deployment.WindowsInstaller.CustomActionProxy`）通过导出入口 `zzzzInvokeManagedCustomActionOutOfProcW` 在进程外宿主的 .NET 环境中拉起封装程序集 `test.old.cs.dll`。
* **真实诱骗原话 / 界面文案**：原文未披露安装向导交互对话细节（MSI 内置标准安装界面，未发现额外诱骗文案或密码框输入界面）。

#### 阶段 3：合法 `wxWidgets` 组件混杂与 `IcedID` 加载边界

* **行为序列与强迫交互**：
  1. 安装包内部机柜及二进制数据流同时混入大量开源 C++ GUI 库 `wxWidgets 3.1.3`（如 `wxCalendarCtrl`、源码路径 `d:\pgbuild64\wxwidgets-3.1.3\...` 及 `wxbase313ud_vc_x64_custom.dll`）正常代码符号，与同日系 `IcedID` ISO 变体（`a5124f40`）呈现高度一致的合法组件混杂手法。
  2. 托管自定义动作执行后用于释放或加载 `IcedID` 银行木马以窃取凭证与横向渗透（依据样本库情报归属）；静态边界说明：本地 `.msi` 为高度封装的复合容器，内部未直接明文暴露外联 C2 URL 或登录框 UI，最终载荷行为归属于动态展开与情报元数据标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MSI 数据库表项、WixSharp 托管入口与组件混杂结构**：
  * 实样全长 `2,134,016` 字节，OLE2 安装数据库内关键静默调度入口与伪装组件锚点如下（非可运行载荷）：
```text
MSI 产品属性   : ProductName=update_671235 | Manufacturer=6765 | Cabinet=#update_671235_.cab
托管调用入口   : CustomAction=MyAction -> zzzzInvokeManagedCustomActionOutOfProcW (SfxCA.pdb)
封装托管程序集 : test.old.cs.dll (入口类方法: test.old.cs!Test.CustomActions.MyAction) + WixSharp.dll + CustomAction.config
混杂开源组件   : wxbase313ud_vc_x64_custom.dll | wxCalendarCtrl | d:\pgbuild64\wxwidgets-3.1.3\...
```
* **对抗原理与防御缓解**：
  * **对抗原理**：以“原生安装包外壳 + 合法第三方开源 C++ GUI 库符号混杂 + 托管 `SfxCA` 进程外 .NET 自定义动作”三层掩护替代传统脚本或裸二进制投放，隐藏实际恶意执行入口并规避静态启发式扫描。
  * **防御缓解**：禁止普通终端用户执行无受信任代码签名的外来 `.msi` 安装包；对 `msiexec.exe` 触发 `zzzzInvokeManagedCustomActionOutOfProcW` 加载临时托管程序集并衍生可疑子进程或外联行为实施实时行为拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399/](https://bazaar.abuse.ch/sample/2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399/)（来源池：`live_malwarebazaar`；情报标签：`IcedID, msi`；原始文件名 `build-100.msi`；首次捕获 `2023-11-29`）
  * **SHA-256**：`2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399`（加密归档包 ZIP SHA-256：`3e324dd607dfd40d85d82eab3cfd52f92041ec16b69609e95cb2e79f4581ddcd`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/IcedID-WixSharp-MSI_2374fd5d049c_2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/IcedID-WixSharp-MSI_2374fd5d049c1b8f.msi`
  * **本地历史归档路径**：[2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2374fd5d049c1b8f/2374fd5d049c1b8f1b7fd3115f035e9f154b1f04e1cc276507930811fe349399.msi)
