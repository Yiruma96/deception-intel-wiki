# [sample] Windows 2023-05 MetaStealer（OneNote 笔记 review.one 内嵌伪造 Chrome 112 MSI 实样 · 1ad3662b）

* **攻击类型**：其他用户行为诱骗 · OneNote 笔记容器内嵌伪装浏览器安装包（Initial Access / Execution / Defense Evasion） · 利用 `.one` 笔记页面诱饵图像与提示文案诱导用户双击内嵌未签名 `install.msi` 安装器，内层借 `MSI Wrapper` 与伪造 `Google Chrome 112` 品牌元数据静默释放次级可执行体
* **活跃时间与地区**：2023-05-04 首次捕获归档（来源池：`live_malwarebazaar`；`.one` 页面创建时间戳 `Tuesday, May 2, 2023 2:12 AM`） · 面向 Windows 办公终端用户；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **文档诱饵载体**：原始交付文件名 `review.one`（Microsoft OneNote 节文件，实测 `3,361,760` 字节，魔数 `e4525c7b8cd8a74d`；含画布图像 `Untitled picture.png` / `Untitled picture.jpg` 及内嵌对象 `install.msi`，源路径记录 `C:\Users\user\Desktop\install.msi`）
  * **内嵌 MSI 包装与伪装属性（偏移 `47,780` 处 OLE2 容器，无数字签名）**：由第三方包装工具 `MSI Wrapper (10.0.50.0)` 构建（`BZ.COMPANYNAME=EXEMSI.COM`、`BZ.BASENAME=install.exe`、`BZ.ELEVATE_EXECUTABLE=never`、`BZ.INSTALLMODE=EARLY`、`BZ.FIXED_INSTALL_ARGUMENTS=/VERYSILENT`），同时伪装 `ProductName=Google Chrome`、`ProductVersion=112.0.5615.138`、`Manufacturer=Google LLC`、`GUID={68AACFDD-4C27-4450-9C2C-22E0600C0F4E}`；含自定义动作组件 `MsiCustomActions.dll`（PDB 路径 `C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions.pdb`）
  * **恶意家族**：`MetaStealer`（MalwareBazaar 归档标签 `embedded_MSI` 与原档案家族归属）
  * **SHA-256**：`1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c`（原始归档包 SHA-256：`ceb4fe7dc689dbbf1d80fa80db38c0a7967ae86276cac75903c435822d9f0785`，体积 `2,727,449` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_1ad3662bd1d6_1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_1ad3662bd1d6f59d.one`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以文档审阅主题 OneNote 笔记诱导双击内嵌附件

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者向目标投递命名为 `review.one` 的 OneNote 笔记文件，以“私密文件审阅”名义诱导在 OneNote 客户端中打开。
  2. 笔记画布内放置提示文本与图像元素掩盖真实附件边界，引导用户双击笔记内的嵌件对象 `install.msi`。
* **真实诱骗原话 / 界面文案**：

> **【OneNote 笔记画布诱骗提示文案与文件标识（提取自本地实样 UTF-16LE 流）】**
> * 交付笔记文件名与内嵌对象名：`"review.one"` / `"install.msi"`
> * 笔记页面提示语：`"DOUBLECLICK TO OPEN PRIVATE DOCUMENT "`（英语：“双击以打开私密文档”）

#### 阶段 2：拉起伪装 `Google Chrome 112` 的未签名包装器 MSI

* **行为序列与强迫交互**：
  1. 用户在 OneNote 中确认并双击内嵌对象后，由系统安装引擎加载 `.one` 容器偏移 `47,780` 字节处封装的完整 OLE2 MSI 安装包（无数字签名）。
  2. 该 MSI 将公开元数据伪造为 `Google Chrome`、`112.0.5615.138` 与 `Google LLC`，借常见正版浏览器标识掩饰异常安装提示。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 MSI 伪装浏览器品牌标识（提取自本地实样 MSI 表字符串）】**
> * `"Google Chrome"` / `"Google Chrome 112.0.5615.138"` / `"Google LLC"`

#### 阶段 3：免提权静默释放封装可执行体并窃密

* **行为序列与强迫交互**：
  1. 安装包内嵌 `MSI Wrapper` 属性设置 `BZ.ELEVATE_EXECUTABLE=never` 与固定静默参数 `/VERYSILENT`，经 `MsiCustomActions.dll` 释放并执行内层封装的 `install.exe`（通过 `WRAPPED_ARGUMENTS` 传递隐藏运行参数）。
  2. 静态分析边界说明：本轮仅对 `.one` 容器与内嵌 MSI 元数据及字符串进行静态提取，未解包运行内层 `install.exe`；关于 `MetaStealer` 窃取 Chrome/Edge 密码库、Cookie 与加密钱包的最终行为依据原档案与 MalwareBazaar 情报归属。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OneNote 容器与内嵌 MSI 包装结构摘要（提取自本地实样 `1ad3662b...one`，非可执行配置锚点）**：

```text
Outer Container  : Microsoft OneNote Section (Magic e4525c7b8cd8a74d, 3,361,760 bytes)
Canvas / Decoy   : Text="DOUBLECLICK TO OPEN PRIVATE DOCUMENT " | Assets=Untitled picture.{png,jpg}
                   Embedded Object: install.msi (Source: C:\Users\user\Desktop\install.msi)
Inner OLE2 / MSI : Offset 47,780 (PE MZ at 80,548) | Unsigned (No Authenticode Signature)
Spoofed Identity : ProductName="Google Chrome" | Version="112.0.5615.138" | Manufacturer="Google LLC"
                   GUID={68AACFDD-4C27-4450-9C2C-22E0600C0F4E}
Wrapper Config   : MSI Wrapper 10.0.50.0 | BZ.COMPANYNAME=EXEMSI.COM | BZ.BASENAME=install.exe
                   BZ.ELEVATE_EXECUTABLE=never | BZ.FIXED_INSTALL_ARGUMENTS=/VERYSILENT | WRAPPED_ARGUMENTS
CustomAction DLL : MsiCustomActions.dll (PDB: C:\ss2\Projects\MsiWrapper\MsiCustomActions\Release\MsiCustomActions.pdb)
```

* **对抗原理与防御缓解**：
  * **对抗原理**：利用企业文档格式 `.one` 作为非传统载荷容器绕过针对独立 `.exe`/`.msi` 附件的邮件网关限制，在内层叠加 `MSI Wrapper` 静默免提权配置与伪造的 `Google Chrome` 品牌属性降低用户与安全审计的警觉。
  * **防御缓解**：文件安全网关与端侧引擎应对 `.one` 节文件实施内嵌 OLE2/MSI/PE 流递归提取检查；针对未携带对应厂商（如 `Google LLC`）有效数字签名却冒充知名浏览器品牌、或封装 `EXEMSI` 包装器并由 `ONENOTE.EXE` 直接派生 `msiexec.exe` 安装的执行链予以阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c/](https://bazaar.abuse.ch/sample/1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c/)（来源池：`live_malwarebazaar`；捕获日期：`2023-05-04`；原始文件名：`review.one`；标签：`embedded_MSI`）
  * **SHA-256**：`1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c`（原始归档包 SHA-256：`ceb4fe7dc689dbbf1d80fa80db38c0a7967ae86276cac75903c435822d9f0785`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer_1ad3662bd1d6_1ad3662bd1d6f59db2c6875873efb388980359e1af16c355bc5eee190704456c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer_1ad3662bd1d6f59d.one`
