# [事件] 假Facebook安全页滥用FileFix诱导资源管理器地址栏植入StealC

* **攻击类型**：FileFix 社会工程学命令诱导（滥用 HTML 文件上传对话框与 Windows 文件资源管理器地址栏，结合 JPG 图像隐写与多阶段脚本投递 StealC 窃密木马）
* **活跃时间与地区**：2025 年 9 月上旬起在野活跃（Acronis 于 2025 年 9 月 16 日披露过去两周快速迭代；ESET/Canon ITS 于 2025 年 11 月月报收录相关样本，并于 12 月 25 日发布分析） · 全球多语种定向传播（钓鱼站内置阿拉伯语、俄语、印地语、日语、波兰语、德语、西班牙语、法语、马来语、乌尔都语等 16 种语言；VirusTotal 提交来源涉及美国、孟加拉国、菲律宾、突尼斯、尼泊尔、多米尼加共和国、塞尔维亚、秘鲁、中国、德国等；主 C2 服务器位于德国；同期 *Fix 类攻击整体增长超 500%）
* **涉事软件与样本**：
  * **伪装载体**：仿冒 Facebook / Meta Help Support 账号安全与申诉页面
  * **钓鱼与分发域名**：`facebook[.]meta-software-worldwide[.]com`、`facebook[.]windows-software-downloads[.]com`、`facebook[.]windows-software-updates[.]cc`、`facebook[.]windows-software-updates[.]com`、`elprogresofood[.]com`、`mastercompu[.]com`、`thanjainatural[.]com`、`Grabify[.]link/5M6TOW`
  * **托管平台与隐写载体**：BitBucket 公开仓库（`Bitbucket[.]org/pibejiloiza/`、`Bitbucket[.]org/brubroddagrofe/`、`Bitbucket[.]org/creyaucuronna-4413/`）托管的田园/微距风格 JPG 图像（如 `pexels-willianmatiola-33593998-3[.]jpg`）及后期 `.log` 首阶段脚本
  * **恶意家族**：Go 语言 Shellcode 加载器（早期变体为 OLLVM 混淆二进制）、StealC 信息窃密器（ESET 分析的同类变体中还观测到拉取外部 VBScript 并多轮下载）
  * **主 C2 地址**：`77[.]90[.]153[.]225`
  * **窃取范围**：主流及中文浏览器（Chrome、Firefox、Opera、Internet Explorer、Tencent QQ、Quark、UC Browser、Sogou Explorer、Maxthon）、加密货币钱包（Bitcoin、Dogecoin、Raven、Daedalus、Mainnet、Blockstream、WalletWasabi、Ethereum、Electrum、Electrum-LTC、Ledger Live、Exodus、ElectronCash、MultiDoge、Jaxx Liberty、Atomic Wallet、Binance、Coinomi、Guarda）、即时通讯/邮件/VPN/游戏及云凭据（Thunderbird、Telegram、Discord、Tox、Pidgin、Ubisoft Game Launcher、Battle.net、OpenVPN、ProtonVPN、Azure 与 AWS 密钥）
  * **披露样本 SHA-256**：
    * `70AE293EB1C023D40A8A48D6109A1BF792E1877A72433BCC89613461CFFC7B61`
    * `06471E1F500612F44C828E5D3453E7846F70C2D83B24C08AC9193E791F1A8130`
    * `08FD6813F58DA707282915139DB973B2DBE79C11DF22AD25C99EC5C8406B234A`
    * `2654D6F8D6C93C7AF7B7B31A89EBF58348A349AA943332EBB39CE552DDE81FC8`
    * `FD30A2C90384BDB266971A81F97D80A2C42B4CEC5762854224E1BC5C006D007A`
    * `1D9543F7C0039F6F44C714FE8D8FD0A3F6D52FCAE2A70B4BC442F38E01E14072`
    * `1801DA172FAE83CEE2CC7C02F63E52D71F892D78E547A13718F146D5365F047C`
    * `7022F91F0534D980A4D77DF20BEA1AE53EE02F7C490EFBFAE605961F5170A580`
    * `B3CE10CC997CD60A48A01677A152E21D4AA36AB5B2FD3718C04EDEF62662CEA1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：账号停用恐吓邮件与多语种高仿申诉页引流

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼邮件或恶意广告（ESET 亦指出可通过邮件链接或浏览网页时的恶意广告）向受害者发送伪装为 Facebook 安全团队的通知，声称其账号面临封禁或删除风险，诱骗其点击链接进入高仿 Meta Help Support 申诉站点。
  2. 钓鱼页面根据访客环境自动匹配多语种界面（内置 16 种语言翻译），展示账号“因被举报或违反规定将于 7 天后停用”并给出具体停用日期，同时威胁若 180 天内不采取行动将永久删除账号，紧接着提供看似官方的申诉按钮引导进入下一步。
* **真实诱骗原话 / 界面文案**：

> **【按钮文案】**
> * `"Request a Review"`（请求审核）
>
> **【原文转述话术】**
> * 钓鱼页声称受害者的 Facebook 账号已被举报且不符合平台规定，当前不可用；若不处理，账号将在 7 天内被停用（页面附带具体截止日期），若 180 天内未采取行动则将被永久移除，需点击 `"Request a Review"` 按指引提交申诉。

#### 阶段 2：借 FileFix 文件上传框诱导“复制路径并打开资源管理器”

* **行为序列与强迫交互**：
  1. 受害者点击申诉后，页面切换至分步操作指引界面：早期变体称需打开名为 `Identity.pdf` 的文件并填写信息上传证件以防止删号；后续变体则改称 Meta 团队已共享一份记录违规详情的 `"Incident Report"`（`Incident_reported.pdf`）PDF 文件，要求先打开查看再完成申诉。
  2. 网页不要求用户按 `Win + R` 打开终端，而是引导用户先点击页面上的 `"Copy"` 按钮（将长段 PowerShell 命令写入剪贴板），再点击利用 HTML 文件上传功能伪造的 `"Open File Explorer"` 按钮。
  3. 浏览器随即弹出正常的 Windows 文件上传选择窗口（用户视角下以为只是常规的“文件资源管理器”），网页同时指引其选中窗口顶部的地址栏。
* **真实诱骗原话 / 界面文案**：

> **【界面按钮与伪造文件名】**
> * `"Copy"`（复制）
> * `"Open File Explorer"`（打开文件资源管理器）
> * `"open File Explorer"`（打开文件资源管理器）
> * `"Identity.pdf"` / `"Incident Report"` / `C:\Users\Default\Documents\Meta\Facebook\Shared\Incident_reported.pdf`
>
> **【原文转述话术】**
> * 引导页面向受害者宣称 Meta 团队已共享一份说明申诉流程或违规详情的 PDF 文件（`Identity.pdf` 或 `Incident_reported.pdf`），要求其按四步操作：点击 `"Copy"` 按钮复制文件路径 → 点击 `"Open File Explorer"` 按钮打开资源管理器并选中地址栏 → 粘贴路径并按 `Enter` → 打开文件后填写所需信息。

#### 阶段 3：地址栏视觉遮蔽触发 PowerShell 与伪造报错闭环

* **行为序列与强迫交互**：
  1. 受害者在文件上传窗口的地址栏按 `Ctrl + V` 粘贴并按下回车。由于攻击者在剪贴板指令末尾追加了一个包含大量前置空格的字符串变量及伪造 PDF 路径（例如 `$z='   ...   C:\Users\Default\Documents\Meta\Facebook\Shared\Incident_reported.pdf'`），2048 字符宽度的地址栏默认仅右对齐显示末尾的 `.pdf` 路径，完全遮蔽前端的 PowerShell 启动指令（且未使用传统 ClickFix 常见的 `#` 注释符以绕过规则检测）。
  2. 浏览器进程随即在后台拉起隐藏窗口的 PowerShell 执行首阶段脚本（晚期版本已将完整首阶段脚本迁移托管至 BitBucket 上的 `.log` 文件中）。
  3. 与此同时，为防止受害者起疑或察觉未看到 PDF，脚本执行完毕后与钓鱼页联动弹出伪造错误提示，使受害者误以为只是文件未找到或步骤未完成而被卡在申诉流程中，掩盖后台木马落地。
* **真实诱骗原话 / 界面文案**：

> **【脚本伪造弹窗与页面阻塞提示】**
> * `"No file is found"`（未找到文件）
> * `"Please complete the steps."`（请完成上述步骤。）
> * `"Cannot open file!"`（无法打开文件！）
>
> **【原文转述话术】**
> * 后台脚本在投放载荷后主动触发错误弹窗提示文件无法打开，网页端点击继续按钮则提示未能接收解锁请求或要求先完成既定步骤，借此在受害者前端制造“流程卡住”假象。

#### 阶段 4：JPG 隐写二阶段脚本解包与 StealC 窃密器落地

* **行为序列与强迫交互**：
  1. 首阶段脚本向 BitBucket 仓库（早期曾使用自建域名如 `elprogresofood[.]com`）下载看似无害的风景或微距 JPG 图像至 `%TEMP%` 目录。
  2. 脚本按硬编码字节偏移量从 JPG 图像尾部截取明文嵌入的第二阶段 PowerShell 脚本并在内存中执行；第二阶段脚本再次读取同一张 JPG 图像中的指定字节区间，经 RC4 解密与 gzip 解压提取出可执行文件（支持同时释放多个 `.exe` 与 `.dll`）。
  3. 释放的 Go 语言加载器通过 `conhost.exe` 启动（并在 12 分钟后清理落地母体文件），经显卡设备名反虚拟机校验与运行时 API 名称解密后，在内存中解密加载 Shellcode 并展开最终载荷 **StealC**。
  4. StealC 全面搜集本地浏览器凭据、多款主流及国产小众浏览器数据、加密货币钱包、通讯/VPN/游戏客户端及 Azure/AWS 云凭据，回传至位于德国的主 C2 服务器 `77[.]90[.]153[.]225`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页前端重度混淆与多语种工程化**：钓鱼站约 18,000 行 JS 逻辑被压缩混淆为约 12 行，采用随机字母组合命名变量与函数，插入大量死代码与逻辑分片以阻碍静态审计；内置 16 种语言本地化字典以支撑全球化分发。
* **FileFix 剪贴板视觉遮蔽变体**：不同于依赖 `Win + R`（受 `MAX_PATH` 260 字符限制）与 `#` 注释截断的传统 ClickFix，本案利用 HTML 文件上传调用资源管理器地址栏（支持高达 2048 字符），并以末尾字符串变量赋值拼接大量空白字符和伪造 `.pdf` 路径的方式替代 `#` 注释，规避基于 `#` 特征与窗口进程链（`explorer.exe` 直接派生）的检测策略。
* **首阶段脚本分段拆解与加密传输**：将 .NET 类与命名空间拆分为短变量在运行时动态拼接调用，对核心下载逻辑进行 Base64 编码，并在后续变体中进一步引入硬编码密钥的十六进制 XOR URL 加密及 BitBucket `.log` 远端分片托管。
* **双层 JPG 隐写载荷机制**：同一张 AI 生成风格的正常 JPG 文件同时承载两部分隐藏数据——明文尾部附加的二阶段解析脚本，以及经 gzip 压缩与 RC4 加密的可执行文件字节流，使单次网络下载表面仅呈现普通图片请求。
* **Go 加载器反分析与运行时解析**：加载器对字符串及 Windows API 名称实施运行时解密（但 Acronis 观察到其解密包装函数名如 `getNtAllocateVirtualMemory`、`getEnumDisplayDevicesA` 尚保留明文），并调用 `EnumDisplayDevicesA` 比对虚拟化环境显卡黑名单以检测沙箱与虚拟机。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FileFix in the wild! New FileFix campaign goes beyond POC and leverages steganography - Acronis](https://www.acronis.com/en/tru/posts/filefix-in-the-wild-new-filefix-campaign-goes-beyond-poc-and-leverages-steganography)
  * [【2025年11月 マルウェアレポート】ソーシャル・エンジニアリング手法「FileFix」とは - ESET/Canon ITS](https://eset-info.canon-its.jp/malware_info/malware_topics/detail/malware2511.html)
