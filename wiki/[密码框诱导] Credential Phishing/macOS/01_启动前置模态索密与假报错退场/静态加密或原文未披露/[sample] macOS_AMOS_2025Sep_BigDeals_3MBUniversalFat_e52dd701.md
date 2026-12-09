# [sample] macOS_AMOS_2025Sep_BigDeals_3MBUniversalFat_e52dd701（2025-09-05 AMOS 3.28 MB 膨胀双架构实样 update）

* **攻击类型**：密码框诱导（macOS 假系统模态密码框）· 电商促销名义伪装 + 体积膨胀双架构载荷窃密
* **活跃时间与地区**：2025-09-05 首次捕获 · 面向 macOS Intel (`x86_64`) 与 Apple Silicon (`arm64`) 双架构用户 · 样本体积达 `3,278,568` 字节（3.28 MB，较常规 479 KB 变体膨胀近 7 倍；未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **伪装交付文件名**：`update`（3,278,568 字节，Universal Fat Mach-O）
  * **恶意家族**：`AMOS`（`Atomic macOS Stealer` / `AmosStealer`）
  * **伪装标识与标签**：档案情报记录其内部标识伪装为电商/折扣风格词 `bigdeals`（Ad-Hoc 临时签名）；MalwareBazaar 情报标签：`AmosStealer`、`InfoStealer`、`macho`、`macOS`
  * **签名状态**：静态解析无开发者证书链与公证信息（`certs=[]`、`entitlements=[]`）
  * **高危能力与 API**：导入 `_system` 与 libc++ 异常符号 `__ZNSt3__120__throw_system_errorEiPKc`；同家族动态窃密覆盖系统登录密码、macOS 钥匙串、浏览器凭据与加密钱包
  * **样本 SHA-256**：`e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350`
  * **归档包 SHA-256**：`20050fe2d1197b1df488a1381b5cd6f692f45acbe1087c092fb0ca8aca1638fb`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_e52dd70113d1_e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_e52dd70113d1c6eb.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：促销与更新双层伪装投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷命名为 `update`，并结合 `bigdeals` 电商促销/限时优惠题材作为社工掩护投放至 macOS 用户端。
  2. 载荷体积主动膨胀至 `3,278,568` 字节（3.28 MB），与同家族 479 KB（`d266c16e`）、5.10 MB（`48ef6835`）变体构成多档体积光谱，旨在对抗基于固定体积区间与文件哈希的黑名单查杀。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助 `bigdeals` 电商折扣促销名义及 `update` 系统/应用更新名称降低受害者防备，诱导下载并运行载荷。

#### 阶段 2：无公证载荷侧载与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 二进制无 Apple 开发者证书与公证链（`signed=false`、`certs=[]`、`entitlements=[]`），默认双击会触发 Gatekeeper 拦截。
  2. 依赖外层促销或更新诱饵引导用户通过右键「打开」或去除隔离属性绕过安全提示放行执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

#### 阶段 3：前置系统模态假密码框强迫索密

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族双段式交互序列，在展示真实功能界面之前，通过 `osascript`（`display dialog ... with hidden answer`）或原生 `NSAlert` + `NSSecureTextField` 立即切出仿冒 `System Preferences`（系统偏好设置）的模态密码框。
  2. 弹窗以安装更新、验证身份或继续操作为名索取 macOS 登录密码，输入内容以隐藏回显形式采集并转交后台命令处理。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在促销或更新伪装入口之后立即弹出系统风格隐藏密码框，声称需要管理员/登录密码以继续完成安装或验证身份（本样本二进制内无明文 UI 字符串残留，以下配图为同家族序列真实系统权限密码框界面参照）。
>
> **【同家族序列参照界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 3 实景（同家族序列真实界面参照）：AMOS 在展示任何真实应用主界面之前先行弹出灰色系统样式模态口令框，附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为隐藏回显密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：C++ 运行时命令编排与凭据窃密外传

* **行为序列与强迫交互**：
  1. 程序导入 `_system` 与 libc++ 异常抛出符号 `__ZNSt3__120__throw_system_errorEiPKc`，在运行期拉起 shell / `osascript` 子进程执行窃密链。
  2. 依据同家族动态行为，后台通过 `sudo -S` 喂入密码并调用 `security` / `dscl` 提取钥匙串凭据，同步遍历浏览器配置目录与加密货币钱包扩展目录，打包压缩后经 HTTPS POST 外传至 C2 或 Telegram Bot。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：假「版本不兼容/缺少组件」报错退场掩护

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族退场掩护序列，完成钥匙串与钱包数据外传后，前台主动弹出伪造的兼容性报错提示，声称文件因缺少必要组件或扩展无法打开。
  2. 借「软件不兼容」表象消除受害者对短暂弹窗或无主界面的怀疑。
* **真实诱骗原话 / 界面文案**：

> **【同家族序列参照界面文案】**
> * `"Please click the ▶ button on the top bar to continue. The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the \"Compatibility Wizard\" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“请点击顶栏的 ▶ 按钮继续。由于兼容性问题无法打开该文件，这通常发生在缺少所需组件或扩展时。使用 ▶（或 ⌘+R）启动‘兼容性向导’将解决该问题，它将自动安装最新组件和所需扩展。”）

![阶段 5 实景（同家族序列真实界面参照）：后台窃密完成后前台弹出白底假兼容性报错页面，顶部提示点击顶栏按钮继续，正文称文件因缺少组件或扩展无法打开并引导按快捷键启动 Compatibility Wizard，页面无实体按钮](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构与膨胀体量**：Universal Fat Mach-O（魔数 `0xcafebabe00000002`），涵盖 `x86_64` 与 `arm64` 双架构；实测体积 `3,278,568` 字节，`ncmds = 17`，`LC_SYMTAB sym_count = 74`。
* **符号表与 C++ 运行时锚点**：`api_symbols` 检出 `_system` 与 `__ZNSt3__120__throw_system_errorEiPKc`（libc++ `std::system_error` 异常路径，证实基于 C++ 运行时与 `system()` 的命令执行结构）。
* **签名与元数据状态**：静态侧 `signed = false`、`adhoc = false`、`certs = []`、`entitlements = []`（外部情报标注其伪装 Ad-Hoc `CodeSign ID` 为 `bigdeals`）。
* **静态全量隐匿对抗**：`high_value_strings = []`、`urls = []`、`objc_classes = []`、`objc_methods = []`，促销售伪装文案、密码框文本与 C2 配置均不在静态明文中暴露，结合近 7 倍体量填充实现对抗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地捕获样本与 MalwareBazaar 情报归档整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[AMOS `e52dd70113d1c6eb` 样本页](https://bazaar.abuse.ch/sample/e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350/)
  * 样本 SHA-256：`e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350`（加密归档包 SHA-256：`20050fe2d1197b1df488a1381b5cd6f692f45acbe1087c092fb0ca8aca1638fb`）
  * 本地总库加密包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_e52dd70113d1_e52dd70113d1c6eb9a09eafa0a7e7bcf1da816849f47ebcdc66ec9671eb9b350.zip`
  * 本地总库解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_e52dd70113d1c6eb.macho`
