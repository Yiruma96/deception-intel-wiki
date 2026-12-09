# [sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953（2025-03-22 AMOS 5.61MB逼真体量镜像Installer_v.1.54.dmg：模拟正规桌面安装包体积诱骗绕过拦截窃密）

* **攻击类型**：密码框诱导 · 泛化版本号模板与逼真体量包装的 macOS 恶意 DMG 前置索密
* **活跃时间与地区**：2025-03-22（MalwareBazaar 首次捕获） · 面向通用 macOS 桌面用户群体 · 关联定量指标为单包 DMG 磁盘体积 `5,611,360` 字节（约 5.61 MB），解压后卷体积依解析记录约 `24,142,848` 字节至 `26,421,248` 字节（约 24.1–26.4 MB，膨胀约 4.7 倍），内含 `3` 个 Mach-O 切片
* **涉事软件与样本**：
  * **伪装应用与家族**：泛化通用安装程序 `Installer_v.1.54.dmg`（同批自动化后台模板样本亦含 `Launcher_v.7.38.dmg`、`RVS_v.5.75.dmg` 等 `<Word>_v.<N>.<NN>.dmg` 变体） · 所属恶意家族 `AMOS (AtomicStealer)`
  * **代码签名与元数据特征**：无签名证书文件（`certs=[]`）、无明文 `Info.plist`（`dmg.plists=[]`）与明文安装脚本（`dmg.scripts=[]`），以无品牌泛化模板适配任意鱼叉投递场景
  * **样本哈希**：SHA-256 `22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c` · 原始加密归档 SHA-256 `70ff9a2ebae0bd830578e719bb5f4acad2eef311bd3fccedc0e462ae10aeb8d5`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_22dc8953d4ce_22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_22dc8953d4ce40ab.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（批量版本号模板与逼真体量伪装）

* **行为序列与强迫交互**：
  1. 攻击者通过商业窃密器分发后台自动生成带随机版本号后缀（`<Word>_v.<N>.<NN>.dmg`）的磁盘映像 `Installer_v.1.54.dmg`，借此规避基于固定文件名和静态哈希的拦截清单。
  2. 该镜像刻意将体量提升至 `5,611,360` 字节（5.61 MB，解压后超 24 MB），使文件大小贴近常见正规桌面安装包，削弱用户对“数百 KB 小型 DMG 镜像”的直观警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载与右键点击“OPEN”绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `Installer_v.1.54.dmg` 后，Finder 安装窗口加载深色抽象弧线背景与半透明中央面板（`has_bg_image=true`）。
  2. 面板通过图标与文字明确指引用户执行两步操作：先右键点击（RIGHT CLICK），再点击「OPEN」（打开），从而在用户主动操作下绕过 Gatekeeper 对未公证镜像的常规限制。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装窗口界面文案】**
> * `"1 STEP RIGHT CLICK"`（`第 1 步：右键点击`）
> * `"2 STEP CLICK “OPEN”"`（`第 2 步：点击“打开”`）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 `22dc8953d4ce`）：深色抽象曲线背景上的灰色半透明面板，含鼠标图标与两步指引“1 STEP RIGHT CLICK”“2 STEP CLICK “OPEN””](../../../../assets/samples/macos/22dc8953d4ce_dmg_background.png)

#### 阶段 3：启动前置模态系统设置密码框索密

* **行为序列与强迫交互**：
  1. （静态边界与同族行为说明）容器解包后未见明文安装脚本与外联 URL，静态可读字符串极少；按 AMOS 家族既定动态行为序列，载荷启动后在显示任何真实安装进度或应用界面之前，率先弹出 `System Preferences` 风格的模态密码框（含橙色挂锁图标与 `OK` 按钮）。
  2. 弹窗直接复刻 macOS 真实提权对话框的措辞与外观，以安装初始化或配置更改名义诱导受害者输入本机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原归档记录（基于 AMOS 同族动态参考，本单包 `scripts` 与 `urls` 静态均为空）：弹窗复刻系统提权提示（如「Installer 想要进行更改，请输入密码以允许此操作」或 `System Preferences wants to make changes. Type your password to allow this.`），在密码输错时仍继续弹出收集。

![阶段 3 实景（同序列参考 · 前置索密态）：灰色 System Preferences 风格模态密码弹窗，含橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：窃密外传与假损坏警告退场掩护

* **行为序列与强迫交互**：
  1. 按 AMOS 同族动态链路，取得密码后通过 `security` 等系统指令导出钥匙串（Keychain）、浏览器 Cookie 与凭据、加密货币钱包文件并打包 POST 至 C2 控制端。
  2. 窃密收尾阶段，前台弹出伪造的“应用已损坏且无法打开、建议推出磁盘映像”系统警告窗，促使受害者自行推出 DMG 映像并放弃排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同序列参考 · 退场掩护态）：深色系统警告弹窗，黄色感叹号三角图标，提示应用已损坏且无法打开、建议推出磁盘映像（画面参考弹窗含 Eject Disk Image 与 Cancel 按钮），掩盖后台静默窃密完成](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **容器体量膨胀与稀疏静态面**：磁盘实样体积精确为 `5,611,360` 字节；UDIF 容器解包成功，解压体积在解析记录中达 `24,142,848` 至 `26,421,248` 字节（约 4.7 倍膨胀），`dmg.has_bg_image=true`。容器提取到 `3` 个 Mach-O（部分深层提取器因封装结构差异未能直接导出内部 Mach-O 符号表），镜像内 `plists`、`scripts`、`certs`、`urls` 均为空；可打印行为命中仅见 Apple 通用属性列表 DTD 声明（`http://www.apple.com/DTDs/PropertyList-1.0.dtd`）与 `com.apple.application-identifier` 键名，通过零脚本、零明文 URL 与体量伪装缩小静态检测特征面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2025-03-22`，情报标签 `AMOSStealer, dmg`）
  * 完整 SHA-256：`22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c`（原始归档包 SHA-256：`70ff9a2ebae0bd830578e719bb5f4acad2eef311bd3fccedc0e462ae10aeb8d5`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_22dc8953d4ce_22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_22dc8953d4ce40ab.dmg`
