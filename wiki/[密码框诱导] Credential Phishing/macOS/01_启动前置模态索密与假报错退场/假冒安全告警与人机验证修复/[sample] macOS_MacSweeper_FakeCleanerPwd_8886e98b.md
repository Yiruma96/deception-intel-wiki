# [sample] macOS MacSweeper（8886e98b）：流氓清理软件以清理系统缓存为由诱导输入管理员密码并强推付费实样剖析

* **攻击类型**：高危权限诱导 · 恐吓清理软件（Scareware）借口清理系统缓存诱导输入管理员密码及全盘目录访问
* **活跃时间与地区**：macOS 早期标志性在野恐吓清理木马（收录于 Objective-See 本地恶意样本库）· 全球范围；单包二进制体积 `451,960` 字节，未披露具体感染规模或涉案总金额。
* **涉事软件与样本**：
  * **恶意家族与伪装应用**：`MacSweeper`（Universal Fat 通用二进制，支持 `ppc` / `i386`，体积 `451,960` 字节）
  * **签名状态**：无代码签名（`id=N/A`）
  * **涉诈付费与统计端点**：`hxxp://mac-imunizator[.]net/buy[.]php?user=`、`hxxp://mac-imunizator[.]net/help[.]php?user=`、`hxxp://stats[.]mac-imunizator[.]net/get[.]php`
  * **涉及系统框架与权限面**：`/System/Library/Frameworks/Security.framework/Versions/A/Security`（`AuthorizationCreate`、`AuthorizationExecuteWithPrivileges`）、root 提权访问并删除系统目录、写入 `Library/LaunchAgents` 持久化
  * **主载荷 SHA-256**：`8886e98ba9d80f4fe02e8d6a95909cab71266ba40a74dbb93b7fcea9563880b2`
  * **原始归档 SHA-256**：`6c0a0bac73e119be889960395ea3c1bfe93c2b01b931200cfb004e7fd29620ea`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSweeper_8886e98ba9d8_MacSweeper.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSweeper_8886e98ba9d80f4f.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：流氓清理软件投递与虚假系统扫描恐吓

* **行为序列与强迫交互**：
  1. 恶意程序以 `MacSweeper` 桌面清理及系统优化软件形态在 macOS 上运行。
  2. 程序扫描 `ADSystemCachesPath`、`ADSystemLogsPath` 等系统路径，同族界面向受害者展示夸大的系统缓存、日志与隐私风险「垃圾」计数，配合清理与注册按钮催促用户执行清理。
* **真实诱骗原话 / 界面文案**：

> **【同族界面控件按钮文案（参考）】**
> * `"Clean"` / `"Remove"` / `"Register"`（清理 / 移除 / 注册）
>
> **【原文转述话术】**
> * 界面以「释放 Mac 磁盘空间 / 清理系统缓存与日志」及隐私风险恐吓为借口，诱导用户点击清理操作以触发后续权限与提权流程。

![阶段 1 实景（同行为序列实验室参照）：以「Reclaim disk space on your Mac」磁盘清理与系统维护为名的三步诱导流转，借优化与空间不足话术撬动后续脚本与磁盘访问权限](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_3step_flow.png)

#### 阶段 2：触发系统授权密码框骗取管理员口令

* **行为序列与强迫交互**：
  1. 受害者点击清理按钮后，程序调用 macOS Authorization Services 接口（`AuthorizationCreate` 与 `AuthorizationExecuteWithPrivileges`）弹出系统级授权密码框。
  2. 弹窗定制提示文本谎称需要输入密码才能继续移除系统缓存，诱导受害者交出管理员凭据以获取 root 提权执行能力及全盘/受保护目录操作权限。
* **真实诱骗原话 / 界面文案**：

> **【MacSweeper 静态提取系统授权框提示原文】**
> * `"Please enter your password to continue System Caches removal."`（请输入您的密码以继续移除系统缓存。）

![阶段 2 实景（同行为序列真实 TCC 权限弹窗参照）：macOS 借低敏清理或文件操作借口绕过单文件选择器、诱导用户授权访问受保护目录或全盘文件的典型系统授权界面](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 3：提权删除系统目录、持久化驻留与强推付费

* **行为序列与强迫交互**：
  1. 获取授权后，程序经 `CookiesScanController`（包含 `scanForSystemCaches:`、`startRemovingSystemCaches:`、`startRemovingSystemLogFiles:`）配合 `NSTask`、`popen`、`system` 对系统缓存、日志、偏好设置、Widgets 及 Firefox 配置路径（`ADSystemCachesPath`、`ADSystemLogsPath`、`ADSystemPreferencePanesPath`、`ADSystemApplicationSupportPath`、`ADSystemWidgedtsPath`）执行读取与删除操作，并写入 `Library/LaunchAgents` 实现持久化。
  2. 程序随后向 `hxxp://stats[.]mac-imunizator[.]net/get[.]php` 回传统计信息，并将受害者导向 `hxxp://mac-imunizator[.]net/buy[.]php?user=` 与 `help[.]php?user=` 页面强推付费注册购买。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段付费页具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制形态与签名**：`451,960` 字节 Mach-O Universal Fat（`ppc` / `i386` 双架构），无代码签名（`code_sig.signed=false`），显式动态链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`。
* **关键符号、ObjC 类方法与内置常量**：
  * **定制密码框提示文本**：`Please enter your password to continue System Caches removal.`
  * **提权与命令执行 API**：`_AuthorizationCreate`、`_AuthorizationExecuteWithPrivileges`、`_popen`、`_system`、`.objc_class_name_NSTask`
  * **扫描与删除控制器方法**：`-[CookiesScanController scanForSystemCaches:]`、`-[CookiesScanController startRemovingSystemCaches:]`、`-[CookiesScanController startRemovingSystemLogFiles:]`
  * **系统目录路径常量**：`_ADSystemCachesPath`、`_ADSystemLogsPath`、`_ADSystemPreferencePanesPath`、`_ADSystemApplicationSupportPath`、`_ADSystemWidgedtsPath`
  * **远端统计与付费转化 URL**：`hxxp://stats[.]mac-imunizator[.]net/get[.]php`、`hxxp://mac-imunizator[.]net/buy[.]php?user=`、`hxxp://mac-imunizator[.]net/help[.]php?user=`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地持久化实样的静态逆向剖析档案（无新增外部网页报道链接；关联总览见 [macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](../../../../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)）。
* **真实下载样本**：
  * 来源池：Objective-See 本地恶意样本库（`ObjectiveSee_Local`）
  * 主载荷 SHA-256：`8886e98ba9d80f4fe02e8d6a95909cab71266ba40a74dbb93b7fcea9563880b2`（归档 SHA-256：`6c0a0bac73e119be889960395ea3c1bfe93c2b01b931200cfb004e7fd29620ea`）
  * 本地总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSweeper_8886e98ba9d8_MacSweeper.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSweeper_8886e98ba9d80f4f.bin`
