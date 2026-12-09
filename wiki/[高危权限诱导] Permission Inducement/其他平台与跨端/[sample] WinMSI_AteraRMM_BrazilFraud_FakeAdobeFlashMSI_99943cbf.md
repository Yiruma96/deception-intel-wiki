# [sample] 巴西金融欺诈伪装 Adobe Flash 安装包（Adobeflash.msi）武器化 AteraAgent MSI 样本分析（99943cbf）

* **攻击类型**：商业远控工具（RMM）滥用 / 金融欺诈 / 高危权限诱导（假冒 Adobe Flash 浏览器插件更新 + 预配置租户的 AteraAgent MSI 静默部署接管真机网银）
* **活跃时间与地区**：2024-11-05（首次捕获）· 巴西（`BR`，金融欺诈场景，标签 `Atera, BR, fraud, msi, rmm`）· 具体发案数、感染量与涉案金额原文未披露
* **涉事软件与样本**：伪装应用与原始交付文件名 `Adobe Flash` 安装包（`Adobeflash.msi`，体积 `2,994,176` 字节）；实际内部载体 `AteraAgent`（`Atera` 商业 RMM 安装器，恶意归类 `Atera-RMM-Fraud`）；实测硬编码黑产集成商与租户凭据 `INTEGRATORLOGIN = gavirialoaran@gmail.com`、`ACCOUNTID = 001Q300000MsCh3IAF`；实样 SHA-256 `99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06`（关联加密归档 ZIP SHA-256 `8b8aa8464964e5db0ac26b6dc5bd3cd9adc6cf2e5b54854e5f24b178b74a0593`）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Atera-RMM-Fraud_99943cbf5119_99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Fraud_99943cbf5119b457.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒 Adobe Flash 浏览器插件更新诱导下载

* **行为序列与强迫交互**：
  1. 攻击者面向巴西金融欺诈场景，将正版商业 RMM 安装包直接重命名为 `Adobeflash.msi`，通过虚假浏览器插件更新提示、网银客服引导或带外技术协助话术，诱导受害者下载该 MSI 安装包。

![阶段 1 实景（同序列带外远程协助引导机制参照）：Windows Quick Assist「Get help」窗口，展示以技术支持协助为借口引导受害者输入安全代码或运行指定协助程序的典型交互入口](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 插件更新与金融欺诈诱导】**
> * 攻击者将商业远控安装包改名为 `Adobeflash.msi`，诱导受害者双击执行以“更新浏览器 Flash 插件”或配合网银操作支持。（原文未披露具体页面逐字话术）

#### 阶段 2：名实背离与 Windows UAC 提权确认放行

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Adobeflash.msi` 后，虽然外部文件名伪装为 Adobe 浏览器组件，但其内部载体为正版 `AteraAgent` MSI 安装器，在商业软件信任属性掩护下弹出 Windows User Account Control (UAC) 提权确认窗口。
  2. 受害者在“正在安装所需插件/文档组件”的心理预期下点击「Yes」授予管理员权限，放行后续系统服务安装。

![阶段 2 实景（同序列 Windows 11 安全桌面 Adobe 签名安装器 UAC 提权确认参照）：以 Adobe Acrobat Reader DC Installer（Verified publisher: Adobe Inc.）请求设备变更与管理员授权确认的官方 UAC 弹窗为例，展示伪装 Adobe 体系组件时的典型用户放行界面](../../assets/samples/windows/ref_official_win11_uac_signed_adobe_cred.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外弹窗话术。

#### 阶段 3：静默部署 AteraAgent 并绑定攻击者租户账号

* **行为序列与强迫交互**：
  1. 获得 UAC 放行后，Windows Installer 调用 `SfxCA.dll` 与 `zzzzInvokeManagedCustomActionOutOfProcW` 托管自定义动作，在后台静默安装 `AteraAgent.exe` 及其配置文件 `AteraAgent.exe.config`。
  2. 安装过程读取二进制属性表中硬编码的集成商邮箱与租户 ID（`INTEGRATORLOGIN = gavirialoaran@gmail.com`、`ACCOUNTID = 001Q300000MsCh3IAF`），在无明显交互窗口的情况下完成远程运维服务驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：真机桌面远程接管与绕过银行风控盗刷

* **行为序列与强迫交互**：
  1. `AteraAgent.exe` 上线后，诈骗分子从远端控制面板直接接管受害者当前已登录网银的真机桌面。
  2. 由于所有转账操作均直接在受害者本机浏览器、常用 IP 地址及原生设备指纹环境下完成，交易行为可彻底绕过银行反欺诈风控系统的异地登录告警与设备指纹校验，从而实施资金盗转。

![阶段 4 实景（同序列商业 RMM 远程运维控制台机制参照，非 Atera 专属面板）：以 SimpleHelp 6.0 技师控制台展示商业 RMM 接管受害终端后的设备列表、屏幕实时查看（Status: In Use）与远程操作能力](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地 MSI 容器与名实冲突特征**：
  * 本地磁盘文件 SHA-256 为 `99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06`，体积 `2,994,176` 字节，文件头魔数 `d0cf11e0a1b11ae1` 确认为标准 OLE/MSI 复合文档。
  * 外部交付名 `Adobeflash.msi` 与 MSI 内部真实产品定义（`AteraAgent.exe`、`AteraAgent.exe.config` 及数据库描述 `"This installer database contains the logic and data required to install AteraAgent."`）构成显著名实冲突。
  * 静态特征命中 `atera`、`rundll32`、`customaction`、`wix`、`msi.dll`、`Cabinet.dll`、`DigiCert` 字符串引用，以及 `SfxCA.dll` 与 `zzzzInvokeManagedCustomActionOutOfProcW` 托管自定义动作接口。
* **实测提取的静默安装参数模板与硬编码集成商凭据**：
  * 从二进制静态字节流直接提取的静默安装参数传递格式与硬编码租户字段如下：
```text
/i /IntegratorLogin="[INTEGRATORLOGIN]" /CompanyId="[COMPANYID]" /IntegratorLoginUI="[INTEGRATORLOGINUI]" /CompanyIdUI="[COMPANYIDUI]" /FolderId="[FOLDERID]" /AccountId="[ACCOUNTID]"
...
INTEGRATORLOGIN: gavirialoaran@gmail.com
ACCOUNTID:       001Q300000MsCh3IAF
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 MalwareBazaar 实时捕获样本的本地深度逆向档案，未另附独立外部网页报告链接（关联上下文为 Luna Moth 等团伙及巴西金融欺诈场景滥用 Atera RMM 的同类攻击链）。
* **真实下载样本**：
  * 家族/来源：`Atera-RMM-Fraud`（MalwareBazaar 实时捕获）
  * 实测 SHA-256：`99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06`（归档 ZIP SHA-256：`8b8aa8464964e5db0ac26b6dc5bd3cd9adc6cf2e5b54854e5f24b178b74a0593`）
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/Atera-RMM-Fraud_99943cbf5119_99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/Atera-RMM-Fraud_99943cbf5119b457.msi`
