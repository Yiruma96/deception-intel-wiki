# [事件] Magniber勒索软件伪造Windows系统与浏览器安全更新页面诱导运行恶意安装包案

* **攻击类型**：伪装系统软件更新诱骗与无文件提权勒索（借助域名误拼劫持与仿冒更新页面诱导运行 `.msi` / `.js` / `.jse` 载荷，绕过 UAC 清除恢复卷影并加密个人文件）
* **活跃时间与地区**：2022 年 2 月 22 日（AhnLab ASEC 披露 `.msi` 安装包再分发战役）；2022 年 9 月出现转向 `.js`/`.jse` 脚本载体战役（HP Wolf Security 于 2022 年 10 月 13 日披露） · 全球范围 · 主要瞄准个人家庭用户（支持 Windows 11 预览版且依赖管理员组 UAC 绕过），已知单机勒索赎金约 2,500 美元；HP 报告共披露 62 个关联脚本 SHA-256 哈希与 8 个恶意分发域名
* **涉事软件与样本**：勒索家族 `Magniber` · 2022 年 2 月 MSI 伪装样本：`Critical.Update.Win10.0-kb4215776.msi`、`Critical.Update.Win10.0-kb6253668.msi`、`Critical.Update.Win10.0-kb5946410.msi`（内嵌 DLL `fup6xl85` 及导出函数 `k7167475hu`，复用此前 `.appx` 变体数字证书，另向 `C:\Users\Public` 释放提权 PE 文件） · 2022 年 9 月 JS/JSE 伪装样本：`SYSTEM.Critical.Upgrade.Win10.0.ba45bd8ee89b1.js`、`SYSTEM.Security.Database.Upgrade.Win10.0.jse`、`Antivirus_Upgrade_Cloud.29229c7696d2d84.jse`、`ALERT.System.Software.Upgrade.392fdad9ebab262cc97f832c40e6ad2c.js`（及提权释放脚本 `Users\Public\hnzpfrdt.tex`） · 关联恶意域名：`totwo[.]pw`、`ittakes[.]fun`、`catat[.]site`、`tinpick[.]online`、`pirlay[.]fun`、`buyaims[.]online`、`orhung[.]space`、`actsred[.]site` · 参考分析样本 SHA-256：`934cfeb5ee3d2ba49831d76dffb1a2658326e1cd90b50779d6670eb2fbdc7ed1` · 其余 61 个关联 JS 样本 SHA-256：`6155453a58b0ba360fd18a32d838c4452fec374c364824b50447500c8fd12e80`、`5b2a5ac50977f41ac27590395bb89c1afd553e58f2979b680d545bff1530a17b`、`79590d91e9131918df458221e8fcb9c5e33d0200f05f9704dcf88167a5515b3f`、`7064eab88837bc68b8c5076300170cd73dbea046c9594b588779082396dbfe4c`、`a292ff42e0e1b58b13c867d2c94da2a5d34caa2e9c30b63610f7e12be5e7d3d9`、`dfa32d8ed7c429b020c0581148a55bc752c35834d7a2b1bae886f2b436285c94`、`c1d1402226179c66570d66290dff2238b6a9f918c81267a61d58f4807f0d911c`、`56fb0d5e2e216f2b4d9846517d9ed23b69fba4f19f2bad71cdce47d9081642eb`、`92ec900b0aa0f8a335cf63d4f313729da2831ffc7d15985adf2d98f2c85c3783`、`c7729a7817a3d63f71d6c9066bd87192d07992ae57fc3d3e6d0e67c5ab9fb213`、`9d665f87440c22e3ae209308e3712a83a67932643be019e18b1ae00dc4ab8cbd`、`b12461bdd88bb2a7f56d11324272ae2a766d560371b2725be6f9d3175fb32f8c`、`abeec5267f6eb9fc9f01f4688a53e83c87898845767b8cd8599c75dbce1766a8`、`aeee31c3649724686cb9ad17fe1ee2b70b1ad1b6cd77cb8b1997aa6e75d49cc5`、`1eba630a870ce1aa840219d77e280cfd05d3d5e5cdea6f382c1c2b8b14ddf04d`、`54a5b06060639a483a8f6c80c8f095fb41e3eb5e7c02c3ad4ba29ee3a9ed7aab`、`76c012f134e81138fb37ac3638488f309662efcc9bb4011ff8e54869f26bb119`、`56d301fe7a6b1a9e21898162b0dada9ff12878c539591052919fabcc36d28541`、`4936cf896d0e76d6336d07cc14fbe8a99fbe10ad3e682dbc12fdfe7070fd1b24`、`6a68217b951f9655e4a7ed13fcfc4696ac5d231450fe7d2be8b6a1d71425752c`、`05cf26eaea577417804075a2458ac63f58a56b7612653d3a4c2ce8fa752bd418`、`266f930572d3006c36ba7e97b4ffed107827decd7738a58c218e1ae5450fbe95`、`9095bbb4b123a353a856634166f193124bdc4591cb3a38922b2283acc1d966d6`、`98d96f56deaec6f0324126fcdd79fd8854d52ac2996d223d0cb0ab4cff13ff7c`、`0c5956b7f252408db7e7b0195bb5419ad3b8daa45ec1944c44e3ec1cca51920f`、`c4f9dbff435d873b4e8ecbab8c1b7d2dbdb969ac75af4b1d325e06eb4e51b3ad`、`5472bce876d0758fb1379260504b791a3b8c95b87fc365f5ce8c3a6424facd34`、`d0375fc9cbb564fb18e0afea926c7faf50464b9afb329913dd5486c7cbb36e2e`、`ad89fb8819f98e38cddf6135004e1d93e8c8e4cba681ba16d408c4d69317eb47`、`99f0e7f06831c6283f5f4dc261a7bcbe4109b4a6717b534c816ca65cd2f05dc4`、`b81f76bd5c6e66b9b3a4f2828e58d557091475bed656c9a8d13c8c0e4b7f3936`、`c6f1da2490fe78b1f281a98c32d6fa88d675598e658d4e660274047e36f1b189`、`dd30688a0e5ac08fc547f44b60f13ef664654c9a8977f7a5f8f619b08c09620b`、`c0bf9153ce1641791b357fdb5c2c596fbbf15991a86f510cc444bdb477574d44`、`bf50794c33eebc9dc2ce3902fe29f683a37da50de3654a2775baa74d0bbd1188`、`b8e76ad7c7857d9985b15dcd064664d198db7201cb9eb6a0e53d81b6002f7d29`、`cc1ce8c687450b082dd19a6c5d868f5798e52422172f91ee4b70cb5ffd9f6fcd`、`a587172f1bbe665cdfc0cbcec54e72d8b9048c77f344ba5076a17fbf620597de`、`c4560eee4b02dc0ef087e48848cc83b270068d167f613f04d43a64025e72c09f`、`82fcea3c48509a1724c0a6ded9e3d3cab775a86588119c35b79355105bd828c4`、`e993e4ddd05007e62e6e2d00e70927933446ff4bcae2b559bb6be3bc5e4ad2d8`、`5b513dfd8f94f9b6e962eb691caa56d52ab4453369108ae3b572e2ee7f9b555d`、`d2d3fbfa73dfeb73a6f5c59fefab8dd99dcff58cefeb0d3b3b1c1a8854178933`、`d80d90ef631bb60b773bf1211f3c53c1cac043674c85eb65dbc457656ba5d4cc`、`757cd5b65155cd115b71021685fcc52a42ee80aca247ea68f41aa0d82dc20fc0`、`bba85d79db69db1b638e24e0a426ccccdc5c95875b8c3a26aa959cce3f6c8575`、`beb5e1c5ba835f29e272b2942b27b63f6f15647f3da51754fcf53c277e0eccf7`、`f41ec94f9d0c7480df2196b3fc5493599d50de222d2c903b173db3e7caff8747`、`397aa7bcc4a574dc30f0a491e03be15da55fa898624c7b15d0197e72802d048d`、`6b18a287aa2c170605409a4675fd600d0597623d174445aaea5a2279bee0c145`、`46d8d6230083254fa324299fc609125ee404e4bbdd3936ddc0235ae21479b655`、`e8663c5c28d8591f06eb7995e0f22b7ae7909f9431786f8557f2c081e0e79fad`、`d3f626d3e533f3b4aa0599c231210d53f709c46f0cfc3d28f0303df544a39b1b`、`814061567356daf6306eb673cfb97cab264c798320bf1b432d396b66393adf83`、`2c93879d024238d23270fab734a5ba530bfba2d35b44d265c8be3c93ff8cf463`、`3055baf30466f1c0f4cd5b78d05fe32ef7fd406dead3ecfcbdef464fdee551b8`、`568e1e3d55a6146f0f899159c3a5183362b8b13304109b49f7394a9fe8c69ea7`、`932d2330dc3c1366a8e956183858246c4052027cae1590d2211186be648fdcf4`、`dfabd6462ab2ecb9fb0cea7caa257841a751c1e91118168ef5a082cf8a25210f`、`fbd69303e6255aae830daba957c8ef62eb6d23340274eb8058826a08e82773db`、`123d7744a407af376b4ee4402ff8bee588b40540bcfba22fb64768d1de8c1861`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（域名误拼劫持与仿冒安全更新下载）

* **行为序列与强迫交互**：
  1. 在 2022 年 2 月战役中，攻击者针对最新版本 Windows 上的 Chrome 与 Edge 用户实施域名误拼劫持（typosquatting），同时针对旧版 Internet Explorer 用户利用 CVE-2021-40444 漏洞分发伪装更新包。
  2. 在 2022 年 9 月战役中，用户访问受控恶意域名页面后被诱导下载伪装为重要防病毒升级或 Windows 10 软件更新的 ZIP 压缩包，内含极具误导性命名的脚本文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意站点与文件命名将载荷伪装为重要的防病毒升级或 Windows 10 关键安全更新（如使用 `SYSTEM.Critical.Upgrade.Win10.0...`、`Antivirus_Upgrade_Cloud...`、`ALERT.System.Software.Upgrade...` 及 `Critical.Update.Win10.0-kb...msi` 等名称），诱导受害者点击下载。

![阶段 1 实景（报告原图）：HP Wolf Security 披露的 Magniber 感染链路流程图（起始于恶意网页下载至文件加密勒索）](../../assets/report_screenshots/p1_perm/threatresearch-ext-hp-co-500dc80519_f4f6a877.png)

#### 阶段 2：诱导运行伪装安装包或脚本载体

* **行为序列与强迫交互**：
  1. 在 `.msi` 变体中，受害者双击运行看似正常 Windows 更新补丁的安装包，MSI 机制通过 `CustomAction` 表自动调用内嵌 DLL（`fup6xl85`）的导出函数 `k7167475hu`。
  2. 在 `.js`/`.jse` 变体中，受害者手动解压下载的 ZIP 文件并双击运行其中伪装系统更新的混淆 JavaScript 脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无文件内存加载与静默 UAC 提权绕过

* **行为序列与强迫交互**：
  1. JS/JSE 脚本借助类 `DotNetToJScript` 技术通过 `MemoryStream` 对象在内存中反序列化加载 .NET 可执行代码，随后通过 `EnumUILanguages` 回调启动第一阶段 Shellcode。
  2. Shellcode 绕开用户态挂钩、按系统版本匹配系统调用号（如 `NtCreateThreadEx`）向其他进程注入第二阶段 Shellcode 后退出自身；若当前家庭用户位于管理员组，载荷进一步在 `HKCU` 注册表项配置 `ms-settings` 关联命令并启动 `fodhelper.exe` 静默绕过 UAC 弹窗提示，无感提权执行编码 VBScript。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Magniber 混淆 JavaScript 加载器代码截图（利用数组查表与 String.fromCharCode 动态构造 ActiveXObject）](../../assets/report_screenshots/p1_perm/threatresearch-ext-hp-co-500dc80519_69d2a482.png)

#### 阶段 4：破坏系统恢复、全盘加密与浏览器弹出勒索信

* **行为序列与强迫交互**：
  1. 提权后的执行流（JS 战役经编码 VBScript 调用 WMI、`bcdedit` 与 `wbadmin`；MSI 战役经释放至 `C:\Users\Public` 的 PE 文件）首先删除卷影副本并禁用系统恢复与备份功能。
  2. 勒索代码随后递归遍历本地文件并按扩展名哈希清单加密改名（附加样本特定的勒索后缀），同时在每个含加密文件的目录写入 HTML 勒索信并在浏览器中自动打开展示。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 浏览器自动打开的 HTML 勒索信向受害者告知文件已被加密，并指示付款指引（报告援引关联情报显示单机勒索金额通常为 2,500 美元）。

---

### 真实样本静态逆向与代码对抗特征

* **载体演进与无文件内存执行链**：由早期 `.appx` 与沿用同证书的 `.msi`（借助 `CustomAction` 调用导出函数）逐步演进为压缩 `.js`/`.jse` 加载器，后者以 `DotNetToJScript` 变体在内存中反序列化 .NET 程序集并借 `EnumUILanguages` 回调执行 Shellcode，大幅减少磁盘落地痕迹。
* **直接系统调用与家庭目标特征**：两阶段 Shellcode 均自行封装系统调用以规避安全软件用户态 API 挂钩，通过 `switch-case` 适配 Windows 10（1803–21H2）、Windows Server 2022 及 Windows 11（含 22H2 及 Insider Preview 预览版）的系统调用编号；涵盖预览版系统及依赖管理员组 UAC 绕过均表明其核心目标为个人家庭用户而非企业终端。
* **静默 UAC 绕过与伪哈希加密碰撞**：针对管理员组用户，载荷利用 `fodhelper.exe` 触发 `HKCU\SOFTWARE\Classes\` 下的关联键值实现无提示提权并清除卷影与系统备份；文件筛查环节则对扩展名计算自定义 `pseudohash` 碰撞匹配清单，因算法存在哈希碰撞导致部分未在清单中的文件同样遭到误加密。
* **端侧防御与缓解要点**：日常使用遵循最小权限原则避免登录管理员账户，将 Windows UAC 调高至「始终通知」（Always notify）以使 `fodhelper.exe` 提权路径失效；仅从 Windows Update 或官方可信渠道下载更新包并坚持定期离线数据备份。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HP Wolf Security - Magniber Ransomware Targets Users with Fake Software Updates](https://threatresearch.ext.hp.com/magniber-ransomware-switches-to-javascript-targeting-home-users-with-fake-software-updates)
  * [AhnLab ASEC - Magniber Disguised as Normal Windows Installer Being Redistributed](https://asec.ahnlab.com/en/32226)
