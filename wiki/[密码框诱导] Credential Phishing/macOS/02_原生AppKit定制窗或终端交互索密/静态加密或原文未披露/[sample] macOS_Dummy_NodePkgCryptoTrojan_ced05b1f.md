# [sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f（OSX.Dummy 35.4 MB Node.js/pkg 封装加密社区木马：终端诱跑、代理劫持与钱包凭据窃密）

* **攻击类型**：密码框诱导 · 加密货币社群终端脚本诱跑与 `zeit/pkg` 封装 Node.js 木马（`OSX.Dummy` 家族）
* **活跃时间与地区**：由 Patrick Wardle 公开披露（本地收录自 `ObjectiveSee_Local` 样本库，归档 `Dummy.zip`）；原文未披露具体发案日期、国家地区及感染量、涉案金额等定量指标。
* **涉事软件与样本**：
  * 伪装应用 / 交付文件：`Dummy.zip` / `Dummy/script`（在加密社群以「免费加密货币工具 / 赠品」名义分发）
  * 恶意家族：`OSX.Dummy`
  * 签名状态：`无代码签名`（无可用证书链，未通过公证）
  * 载荷形态与体积：`Mach-O x86_64`（`magic = cffaedfe07000001`），`35,423,119` 字节（约 35.4 MB），基于 `zeit/pkg` 封装的 Node.js 单文件运行时
  * 样本哈希与本地归档：
    * 主载荷 SHA-256：`ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953`
    * 归档包 SHA-256：`bab793de85b0c5791884df869903ac2ec40ed00909defcdd0041e9935711fa07`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Dummy_ced05b1f429a_Dummy.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Dummy_ced05b1f429ade70.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加密社群管理员伪装与终端诱跑投递

* **行为序列与强迫交互**：
  1. 据 Patrick Wardle 披露及原档案记录，攻击者在加密货币 Slack、Telegram 或 Discord 社群中冒充群组管理员，以「免费加密货币工具 / 赠品」为诱饵进行社会工程学投递。
  2. 攻击者诱导 macOS 用户将执行命令粘贴至终端（Terminal）运行，或直接下载执行无签名的 35.4 MB `script` 可执行程序；若用户直接打开未签名二进制，则需诱导其通过 Gatekeeper「右键 → 打开 / 仍要打开」放行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录攻击者在加密货币社群以「免费加密货币工具/赠品」名义诱导受害者在终端执行脚本或运行下载程序；具体聊天原始台词未在静态样本中留存。

#### 阶段 2：伪装安装所需管理员权限索取密码

* **行为序列与强迫交互**：
  1. 根据 `OSX.Dummy` 家族动态行为记录，载荷启动后在终端或前置提示环节以安装加密工具需要管理员权限为由，引导受害者输入 macOS 管理员开机密码（隐藏输入回显），从而完成后续 `sudo` 提权。
  2. 需说明静态边界：本 35.4 MB 实样由 `zeit/pkg` 封装完整 Node.js 运行时，具体 JS 业务代码与弹窗/终端提示原文均被编译封装于二进制内部，本地静态提取未见明文 `osascript`、AppKit 控件或提示字符串，以下图 1 为同行为序列前置模态索密通用参照界面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录 `OSX.Dummy` 同族动态行为中以「安装需要管理员密码」语义索取口令（如家族典型提示 `"Please enter your password to continue the installation"`，请输入密码以继续安装；该文本封存于 `pkg` 内，未在本地静态明文中直接读出）。

![图 1：步骤 1（核心密码框序列3 前置索密态 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：`OSX.Dummy` 在展示任何真实应用主界面之前先行弹出模态口令框，借安装初始化或安全组件校验名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：提权持久化、代理劫持、钱包窃密与退场掩护

* **行为序列与强迫交互**：
  1. 依据 `OSX.Dummy` 家族公开动态分析与原档案记录，攻击者在捕获口令后通过 `sudo -S` 提权，写入 `/Library/LaunchDaemons/*.plist` 建立开机常驻持久化，并拉起内嵌 Node.js 载荷执行系统代理设置劫持与浏览器、加密钱包凭据读取及外传（部分变体同时下载二阶段脚本或挖矿组件）。
  2. 同行为序列在窃密收尾时通常弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」报错尾窗掩盖后台行为。（注：本地静态字节提取的明文行为字符串与 C2 域名均为空，上述持久化与外传细节属同家族动态参考。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![图 2：步骤 2（核心密码框序列3 退场掩护态 · 窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗）：凭据收割完毕后主动弹出伪造损坏警告诱导用户自行推出 DMG 镜像，掩盖后台已完成静默窃密的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，并注明该磁盘映像从 www.virustotal.com 下载，含 Eject Disk Image 与 Cancel 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与巨型体积封装特征**：
  * 载荷架构：`x86_64` Mach-O（`magic = cffaedfe07000001`），体积膨胀至 `35,423,119` 字节（约 35.4 MB），`ncmds = 16`，`LC_SYMTAB` 符号数高达 `243,692` 条，仅链接 `CoreFoundation` 框架，`bin_certs` 为空（无签名证书）。
* **`zeit/pkg` Node.js 运行时静态符号实证**：
  * 符号表中检出 `/Users/zeit/pkg-fetch/precompile/node/out/Release/libicui18n.a(coptccal.o)` 与 `__ZN4nodeL6DLOpenERKN2v820FunctionCallbackInfoINS0_5ValueEEE`，直接证实其采用 `zeit/pkg` 将 Node.js 运行时与 JS 载荷打包为单文件可执行体。
  * 其余导出符号主体为 `__ZN2v88internal*`（V8 `HeapExplorer` / `MacroAssembler`）、`__ZN6icu_60*`（ICU 国际化库）与 `__ZN6disasm15DisassemblerX645SetCCEPh`，无 Objective-C 类/方法名与 `Security` 框架导入。
* **静态对抗与分析边界**：
  * 借助正常 Node.js 运行时的大体积与海量运行库符号掩盖封装的恶意 JS 逻辑，二进制提取的明文行为字符串（`bin_beh`）与 URL 列表为空，纯静态字符串审计无法直接还原内嵌脚本里的诱导话术与 C2 地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地独立单包实样分析档案，原始归档未附外部网页 URL（档案提及 Patrick Wardle 对 `OSX.Dummy` 的公开披露；库内关联主事件：`[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串`）。
* **真实下载样本**：
  * 样本来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953`
  * 归档包 SHA-256：`bab793de85b0c5791884df869903ac2ec40ed00909defcdd0041e9935711fa07`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Dummy_ced05b1f429a_Dummy.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Dummy_ced05b1f429ade70.bin`
  * 本地解包实体路径：[script](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ced05b1f429ade70/script)
  * 本地加密归档包（Objective-See，密码 `infect3d`）：[Dummy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Dummy.zip)
