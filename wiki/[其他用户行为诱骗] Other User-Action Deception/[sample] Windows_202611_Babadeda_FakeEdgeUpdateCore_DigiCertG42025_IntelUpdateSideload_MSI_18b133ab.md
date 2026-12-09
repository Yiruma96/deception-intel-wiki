# [sample] Windows_202611_Babadeda_FakeEdgeUpdateCore_DigiCertG42025_IntelUpdateSideload_MSI_18b133ab（2026-11 Babadeda 伪微软 Edge 更新核心 MSI 与控制面板隐身实样）

* **攻击类型**：其他用户行为诱骗（Execution / Defense Evasion） · 伪造浏览器更新安装包、控制面板隐身属性滥用与自定义动作静默启动
* **活跃时间与地区**：2026-11-27 首次捕获（MalwareBazaar 归档标签 `Babadeda`） · 面向 Windows 终端；文件体积 `1,646,592` 字节 OLE 复合文档，原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：记录交付文件名 `payload.msi` · 伪装产品名 `Microsoft Edge Update Core`（`ProductCode`: `{5E176695-F368-4ACA-981B-4A1CF2303640}`；`ARPSYSTEMCOMPONENT=1`；不含假密码框 UI） · 内嵌组件列表：`IntelUpdate.exe`、`IntelUpdate.exe.config`、`IntelMaintenance.dll`、`WC1.dll`（`{4C4649C9-CF76-4466-9C78-E6C28F52A899}`）、`IR1.exe`、`IR1.cfg` · 自定义动作：`LaunchBot`、`LaunchVbs`、`LaunchEdgeCA` · 签名证书主题 `EdgeUpdate Test`（时间戳链：`DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1`；含 `ocsp[.]digicert[.]com`、`DigiCertTrustedRootG4[.]crt` 等签名验证链接，非 C2） · 情报归属恶意家族 `Babadeda`（`Babadeda-FakeEdgeUpdate-MSI`） · 实样 SHA-256：`18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395`（加密归档 ZIP SHA-256：`076c34cf3bfc5bc87c25810af81cb121e91b3291a17cef5a6f270593f18e2ed6`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Babadeda-FakeEdgeUpdate-MSI_18b133ab89c7_18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Babadeda-FakeEdgeUpdate-MSI_18b133ab89c71922.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造 Microsoft Edge 更新核心安装包投递与签名包装

* **行为序列与强迫交互**：
  1. 攻击者以浏览器/组件更新诱饵投递 `1.64 MB` 的 Windows 安装包（记录名 `payload.msi`），将安装元数据 `ProductName` 伪造为 `Microsoft Edge Update Core`。
  2. 安装包使用自签测试证书 `EdgeUpdate Test`（有效期 `2026-11-03` 至 `2028-11-03`）签名并附带 `DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1` 时间戳链，在界面与证书校验层面增强伪装可信度。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装包伪造产品标识（提取自实样二进制元数据表）】**
> * `"Microsoft Edge Update Core"`（英文，伪造微软 Edge 更新核心产品名称）

#### 阶段 2：控制面板隐身属性设置与用户目录多组件静默释放

* **行为序列与强迫交互**：
  1. 安装包 Property 表强制配置 `ARPSYSTEMCOMPONENT` 属性，使安装完成后的条目从 Windows“添加或删除程序 / 应用和功能”列表中隐藏，妨碍用户察觉与卸载。
  2. 安装流程通过内嵌 `#files.cab` 将 `IntelUpdate.exe`、`IntelUpdate.exe.config`、`IntelMaintenance.dll`、`WC1.dll`、`IR1.exe` 及 `IR1.cfg` 等文件释放至 `%LOCALAPPDATA%\Microsoft\EdgeUpdate` 目录（`LocalAppDataFolder` / `EDGEDIR`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内嵌 VBScript 自定义动作无窗静默启动载荷

* **行为序列与强迫交互**：
  1. 安装序列注册并触发自定义动作 `LaunchBot`、`LaunchVbs` 与 `LaunchEdgeCA`。
  2. 其中 `LaunchBot` 对应的内嵌 VBScript 逻辑实例化 `WScript.Shell` 对象，动态展开 `%LOCALAPPDATA%` 下伪造 Edge 更新目录路径并以无窗口异步模式静默启动 `IntelUpdate.exe`，进而结合同目录伴随 DLL 完成二阶段载荷加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密器家族归属与静态边界说明

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归类，该样本归属于商业加密器/加载器家族 `Babadeda`。
  2. 静态边界说明：MSI 二进制内直接证实了伪 Edge 产品元数据、`ARPSYSTEMCOMPONENT` 隐藏属性、`IntelUpdate.exe`/`WC1.dll` 等落盘文件清单及 VBScript 自定义动作；二进制内提取的 `digicert[.]com` 链接均属合法代码签名与 CRL/OCSP 时间戳验证基础设施，并非恶意 C2，且本安装包不含假密码框 UI。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE 复合 MSI 隐身与自定义动作对抗机制**：
  * **元数据与界面隐藏**：冒用微软产品名称与英特尔组件命名风格掩护落盘文件名，叠加 `ARPSYSTEMCOMPONENT=1` 抑制系统程序列表展示，并使用带有效时间戳链的测试证书（`EdgeUpdate Test`）绕过无签名拦截。
  * **脚本桥接与侧载布局**：将可执行体与配套 DLL（`IntelUpdate.exe`、`IntelMaintenance.dll`、`WC1.dll`）同步部署至 `%LOCALAPPDATA%\Microsoft\EdgeUpdate`，借 MSI 内嵌 VBScript 自定义动作脱离安装器窗口静默拉起，隔离直接 PE 执行特征。
* **防御缓解措施**：
  * 终端安全策略应校验证书真实发布者是否与产品声称厂商（Microsoft / Intel）一致，严查非微软合法签名的程序向 `%LOCALAPPDATA%\Microsoft\EdgeUpdate` 写盘；针对包含 `ARPSYSTEMCOMPONENT` 隐身标志且内嵌 `WScript.Shell` 静默启动自定义动作的 MSI 安装包实施安装前阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样二进制静态解析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395/](https://bazaar.abuse.ch/sample/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395/)（来源池：`live_malwarebazaar` · 记录交付名 `payload.msi`）
  * **SHA-256**：`18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395`（加密归档 ZIP SHA-256：`076c34cf3bfc5bc87c25810af81cb121e91b3291a17cef5a6f270593f18e2ed6`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Babadeda-FakeEdgeUpdate-MSI_18b133ab89c7_18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Babadeda-FakeEdgeUpdate-MSI_18b133ab89c71922.msi`
  * **关联本地历史归档路径**：[18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18b133ab89c71922/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.msi)；[18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/18b133ab89c71922cc041594872b96f3d0e26942958f185220677b54cc5d2395.zip)
