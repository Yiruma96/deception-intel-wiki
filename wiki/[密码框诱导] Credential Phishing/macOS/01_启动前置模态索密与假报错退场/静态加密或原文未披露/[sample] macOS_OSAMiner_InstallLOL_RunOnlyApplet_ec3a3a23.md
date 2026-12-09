# [sample] macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23（OSAMiner 假冒《英雄联盟》安装器 Install-LOL.app 借 Run-Only AppleScript 逃逸审计与提权驻留实样）

* **攻击类型**：高危权限诱导 · 假冒游戏安装器与 Run-Only AppleScript 逃逸审计、管理员提权及系统名伪装驻留
* **活跃时间与地区**：长期活跃于中文区 Mac 游戏玩家群体 · 面向 macOS 桌面用户的木马投递实样（`applet` 壳体积 25,032 字节 / 约 25 KB；具体波及人数与涉案金额未在原始样本档案中披露）
* **涉事软件与样本**：
  * 恶意家族与伪装应用：`OSAMiner`（归档内路径 `OSAMiner/Install-LOL.app/Contents/MacOS/applet`，假冒《英雄联盟》Mac 安装器/插件）
  * 包标识与核心组件：`CFBundleIdentifier = com.apple.ScriptEditor.id.main`、`CFBundleName = main`；核心恶意脚本编译封装于 `Contents/Resources/Scripts/main.scpt`（`FasdUAS` Run-Only 只运行不可反编译 AppleScript）
  * 签名与二进制形态：Universal Fat 双架构（`i386 + x86_64`），完全无代码签名（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）
  * 样本哈希：主载荷 `applet` SHA-256 `ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4`；原始加密归档 ZIP SHA-256 `4a14eca2cf6f930ad99a867e361090d9341e5fe037e36650215013a442d904d2`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSAMiner_ec3a3a23177e_OSAMiner.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSAMiner_ec3a3a23177e9731.bin`；本地解包留存路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec3a3a23177e9731\applet`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒热门游戏安装器与脚本唤起引流

* **行为序列与强迫交互**：
  1. `OSAMiner` 家族长期瞄准中文区 macOS 游戏玩家群体，利用玩家寻找《英雄联盟》非官方 Mac 客户端安装器或游戏辅助插件的刚需，将恶意负载伪装为 `Install-LOL.app` 诱导下载执行。
  2. 与同类通过 `Script Editor` / AppleScript 跨应用唤起脚本执行的攻击链一致，攻击者利用系统自带脚本运行时机制掩护真实载荷，绕过针对普通 Mach-O 二进制的常规静态查杀。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列 Script Editor 跨应用脚本唤起参照（Jamf Threat Labs 实景参考）】**
> * 未认证脚本创建提示：`"This script is from an unidentified developer. Your security preferences are set to block applications from unidentified developers. Create the script document anyway? Safari requested the creation of this script."`（此脚本来自身份不明的开发者…仍要创建脚本文档吗？），按钮：`"New Script"`（新建脚本）。

![阶段 1 实景（同行为序列 Script Editor 脚本诱导流转参照 · Jamf Threat Labs 披露实景）：利用系统自带 Script Editor 机制绕过常规二进制检查并引导执行后台脚本](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_3step_flow.png)

#### 阶段 2：正版 `applet` 启动壳掩护与 Run-Only 反编译逃逸

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Install-LOL.app` 后，首先启动的是系统 Script Editor 生成的 25 KB 标准双架构通用引导壳 `Contents/MacOS/applet`（`CFBundleIdentifier` 保持默认的 `com.apple.ScriptEditor.id.main`）。
  2. 该 `applet` 二进制仅链接 `CoreServices`、符号表仅 14 个符号且 `api_symbols` 为空，本身不含任何可疑系统调用；所有恶意逻辑均编译封存在 `Contents/Resources/Scripts/main.scpt` 的 `FasdUAS` **Run-Only（只运行不可反编译）** AppleScript 字节码中，使静态源码审计直接失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方原话（Run-Only 编译导致脚本内嵌文案无法直接从字节码反编译读取）。

#### 阶段 3：安装流程掩护下的管理员提权与目录权限诱导

* **行为序列与强迫交互**：
  1. 依据 `OSAMiner` 同族动态行为与关联归档分析，假安装器在运行期间展示游戏安装进度或运行引导界面，以“继续或完成安装需要管理员权限”触发系统真实管理员密码授权框，诱导游戏玩家误以为是正常安装步骤而输入口令。
  2. 在同类 TCC 权限越权链中，恶意脚本亦会以安装必需为由索要受保护目录（Desktop / Documents 等）或完全磁盘访问权限，一旦获批即可通过 `do shell script` 在后台自由读写系统与用户文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术及系统原生 TCC 授权弹窗参照（OSAMiner 同族动态行为与系统模板参考，非 Run-Only 字节直出）】**
> * 假安装器提权说辞（同族动态行为转述）：向玩家提示「安装需要权限」或「继续安装需要管理员权限」，诱导输入真实系统密码。
> * 系统原生 TCC 目录访问弹窗（同序列实景参照）：`'"TextMate" would like to access files in your Desktop folder.'`（“<应用名>”想要访问您“桌面”文件夹中的文件。），下方提供 `Don't Allow`（不允许）与 `Allow`（允许）按钮。

![阶段 3 实景（同行为序列 macOS TCC 目录访问框参照 · Darktrace 披露实景）：在安装流程掩护下绕过文件选择器直接索取受保护目录访问权限](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：伪装 `com.apple.*` 系统服务驻留与后台挖矿收割

* **行为序列与强迫交互**：
  1. 根据 SentinelOne 对 `OSAMiner` 家族的公开动态链分析，脚本获得管理员权限后借助 AppleScript `do shell script` 写入 `LaunchAgents` 自启项，并将驻留进程与任务统一伪装为 `com.apple.*` 苹果系统命名以逃避人工检查与防撤权清理。
  2. 随后从远端下载 XMRig 类加密货币挖矿载荷并在后台静默常驻运行，持续消耗受害者终端 CPU 算力（注：因本地留存实样 `applet` 仅含引导壳且脚本为 Run-Only 态，上述提权命令与挖矿下载 URL 属同族公开动态情报，非 `applet` 壳静态字节直出）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 启动壳与无签名特征**：
  * 本地留存 `applet` 实测大小 `25,032` 字节，SHA-256 为 `ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4`。
  * 文件头魔数为 `cafebabe00000002`（双架构 Universal Fat Mach-O，包含 `i386` 与 `x86_64` 切片），`signed=false`、`adhoc=false`，`certs` 与 `entitlements` 均为空。
* **极简导入表与 Run-Only AppleScript 对抗边界**：
  * `applet` 仅链接 `CoreServices` 框架，`LC_SYMTAB` 仅包含 `14` 个符号且 `api_symbols=[]`。
  * 包结构元数据记录其 `Bundle ID` 为 `com.apple.ScriptEditor.id.main`（`Bundle Name` 为 `main`），通过标准苹果 `Script Editor` 运行时壳加载 `Contents/Resources/Scripts/main.scpt` 中的 `FasdUAS` Run-Only 字节码。
  * 由于 Run-Only AppleScript 在编译时已剥离源代码文本与可反编译符号，纯静态检查 `applet` 二进制时 `bin_beh` 与可提取行为字符串均为空，其真实弹窗文本、Shell 命令与外联 URL 必须结合动态沙箱监控或 Run-Only 字节码专用解析器方能还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附独立外部网页报告链接（本篇依据 Objective-See 样本归档元数据、SentinelOne 对 `OSAMiner` 家族的公开行为描述及本地实样静态检验整理；关联事件参考 `[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串`）。
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`（归档内路径 `OSAMiner/Install-LOL.app/Contents/MacOS/applet`）
  * 完整 SHA-256（`applet` 主载荷）：`ec3a3a23177e973187283048295dac7b7e366ec9d49bdc9f20bdf645c9279cd4`
  * 原始加密归档 ZIP SHA-256：`4a14eca2cf6f930ad99a867e361090d9341e5fe037e36650215013a442d904d2`
  * 本地 `样本总库_All_Samples` 路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSAMiner_ec3a3a23177e_OSAMiner.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSAMiner_ec3a3a23177e9731.bin`
  * 本地辅助留存路径：
    * [applet](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ec3a3a23177e9731/applet)
    * [OSAMiner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OSAMiner.zip)
