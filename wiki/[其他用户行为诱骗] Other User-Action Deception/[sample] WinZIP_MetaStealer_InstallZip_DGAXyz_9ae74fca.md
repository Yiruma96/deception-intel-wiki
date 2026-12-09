# [sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca（2023-07-05 MetaStealer 通用安装压缩包 install.zip 内嵌伪装 Chrome MSI Wrapper 与静默文档掩护实样）

* **攻击类型**：初始访问 / 执行 / 防御规避 · 通用软件安装压缩包投递、MSI Wrapper 伪装合法浏览器安装及安装前拉起合法政府 PDF 文档掩护
* **活跃时间与地区**：2023-07-05 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面端用户；原档案未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与内部组件**：归档原始交付名 `install.zip`（实测 `2,560,365` 字节，ZIP 魔数 `504b0304`）；唯一成员 `data.msi`（实测 `3,178,496` 字节，OLE2 复合文档魔数 `d0cf11e0a1b11ae1`）
  * **MSI 封装工具与伪装标识**：由 `MSI Wrapper (10.0.50.0)`（`EXEMSI.COM`）打包构建，产品元数据伪装为 `Google Chrome` / `Google Chrome 114.0.5735.198`，内部封装 `install.exe`（安装模式 `EARLY`、固定静默参数 `/VERYSILENT`、禁止提权 `BZ.ELEVATE_EXECUTABLE = never`）
  * **合法诱饵 PDF 掩护外链**：`hxxps://dlr[.]sd[.]gov/realestate/forms/purchase_agreement[.]pdf`（安装前置动作通过 `C:\Windows\System32\cmd.exe` 拉起 Edge 浏览器打开合法购房协议 PDF）
  * **恶意家族与外部情报 IOC**：MalwareBazaar 情报标签关联 `MetaStealer`、随机域名 `csyeywqwyikqaiim[.]xyz` 与 IP `45[.]95[.]203[.]6` / `95[.]214[.]11[.]198`（注：上述 `.xyz` 域名与 IP 未在本地 `data.msi` 明文字符串中出现，属外部情报关联标签）
  * **SHA-256**：`9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16`（加密归档包 SHA-256：`1acd0fbc7496376bd8c51c73f5e031888dd465a3adb9e7fca45211af476f9fa5`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_9ae74fca4c5b_9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_9ae74fca4c5bfebf.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通用软件安装包 `install.zip` 投递诱导

* **行为序列与强迫交互**：
  1. 依据原档案情报，攻击者借通用名称 `install.zip` 配合搜索广告或钓鱼邮件向目标投递，并关联高熵随机 `.xyz` 域名分发。
  2. 压缩包解压后仅包含单个 `3.18 MB` 的 Windows 安装包 `data.msi`，不包含显式脚本或伪造登录弹窗。
* **真实诱骗原话 / 界面文案**：

> **【投递载体文件名（情报归档与 ZIP 实测）】**
> * 交付压缩包名：`"install.zip"`；唯一内置成员：`"data.msi"`（原档案未披露投放广告或邮件正文话术）

#### 阶段 2：MSI 安装器伪装 Chrome 114 与拉起合法 PDF 掩护

* **行为序列与强迫交互**：
  1. 目标运行 `data.msi` 时，其安装包元数据伪装为 `Google Chrome 114.0.5735.198`，同时将提权选项设为 `never` 避免触发 UAC 弹窗引起警觉。
  2. 借助 `MSI Wrapper` 安装前置动作属性，安装包首先调用 `cmd.exe` 拉起 Microsoft Edge 浏览器打开合法政府网站购房协议 PDF，转移受害者注意力。
* **真实诱骗原话 / 界面文案**：

> **【MSI 伪装产品元数据（提取自本地 data.msi）】**
> * `"Google Chrome"` / `"Google Chrome 114.0.5735.198"`（英语，伪装产品名称与版本号）

#### 阶段 3：`/VERYSILENT` 静默释放运行 `install.exe` 与静态边界说明

* **行为序列与强迫交互**：
  1. 展示诱饵 PDF 的同时，MSI Wrapper 在早期安装阶段以 `/VERYSILENT` 静默参数执行内嵌 `install.exe`；依据 MalwareBazaar 情报归属执行 `MetaStealer` 窃密并回连 `45[.]95[.]203[.]6` / `95[.]214[.]11[.]198` 及 `csyeywqwyikqaiim[.]xyz`。
  2. 静态分析边界说明：本地取证已核验 `data.msi` OLE2 属性表与 Chrome 伪装字符串，内嵌被封装的 `install.exe` 未单独提取反编译，前述 `.xyz` 域名与 C2 IP 属外部情报关联信息；本地容器不含假密码框 UI。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`data.msi` OLE2 复合文档与 MSI Wrapper 配置属性实测**：
```text
容器形态: OLE2 复合文档 (Magic = d0cf11e0a1b11ae1, 3,178,496 bytes)
封装属性:
  BZ.WRAPPERVERSION = 10.0.50.0 | BZ.COMPANYNAME = EXEMSI.COM
  ProductName       = Google Chrome (114.0.5735.198)
  BZ.BASENAME       = install.exe | BZ.INSTALLMODE = EARLY
  BZ.ELEVATE_EXECUTABLE = never | BZ.FIXED_INSTALL_ARGUMENTS = /VERYSILENT
前置干扰动作:
  BZ.RUN_BEFORE_INSTALL_FILE = C:\Windows\System32\cmd.exe
  BZ.RUN_BEFORE_INSTALL_PARAMETERS -> 启动 msedge 打开 hxxps://dlr[.]sd[.]gov/realestate/forms/purchase_agreement[.]pdf
```
* **架构原理与防御缓解措施**：
  * **架构原理**：利用商业安装包封装器将未知可执行体嵌入伪造 Chrome 标识的 `.msi` 中，结合免 UAC 静默执行与同步打开合法政府 PDF 文档，在终端制造正常打开文档的假象。
  * **防御缓解措施**：严格拦截未签名或发布者与内部 `ProductName` 冲突的 `.msi` 安装包；监控 `msiexec.exe` 在前置安装阶段异常派生 `cmd.exe` 启动浏览器的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本归档记录及本地落盘 ZIP/MSI 实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16`）：[https://bazaar.abuse.ch/sample/9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16/](https://bazaar.abuse.ch/sample/9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_9ae74fca4c5b_9ae74fca4c5bfebfa72f2d13dc0a3e0919769f36fedd3242ecd754d2b2d4da16.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_9ae74fca4c5bfebf.zip`
