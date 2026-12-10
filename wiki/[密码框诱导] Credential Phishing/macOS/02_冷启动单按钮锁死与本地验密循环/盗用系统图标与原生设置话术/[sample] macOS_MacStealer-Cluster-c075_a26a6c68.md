# [sample] macOS MacStealer-Cluster-c075 伪装 DMG 右键绕过与假系统密码框窃密样本（a26a6c68）

* **攻击类型**：密码框诱导（Credential Phishing）· DMG 诱导右键打开绕过拦截 + 非系统宿主假密码框
* **活跃时间与地区**：原文及样本归档未披露具体活跃时间与地理分布（来自 MalwareBazaar 公开恶意样本库）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Cluster-c075`
  * **伪装载体与内层样本**：`a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92.dmg`（文件大小 `10,040,088` 字节；仿冒目标为 `System Preferences` / 应用更新助手）
  * **SHA-256**：`a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92`
  * **攻击面与触发组件**：macOS 桌面端 DMG 安装背景引导图（诱导右键打开）、非系统认证宿主调用原生样式模态密码对话框
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c075_a26a6c688c92_a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c075_a26a6c688c9247b1.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与投递

* **行为序列与强迫交互**：
  1. 攻击者将窃密木马打包进 `.dmg` 磁盘映像（`a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92.dmg`），伪装成应用安装包或更新包诱骗 macOS 用户下载。
  2. 受害者下载映像文件后在本地双击挂载，触发预置的图形化安装引导窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载与右键绕过启动

* **行为序列与强迫交互**：
  1. 挂载 `.dmg` 后，窗口展示定制的紫色渐变安装背景图，左右两侧分别以鼠标右键图标和指针点击图标明确指引受害者不要直接拖拽或普通双击，而是对载荷图标执行“右键单击 → 点击 Open（打开）”，以绕过 macOS Gatekeeper 对未签名/未公证应用的默认阻断。
  2. 受害者按图形指引完成右键打开确认后，伪装应用获得运行权限并在后台激活后续假密码框逻辑。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装背景图实提引导文案】**
> * 步骤 1：`"STEP 1"` / `"Right click"`（第一步：右键单击）
> * 步骤 2：`"STEP 2"` / `"Click \"Open\""`（第二步：点击“打开”）

![阶段 2 实景（本机实拍 · 本样本实提载荷界面，SHA-256 前缀 a26a6c688c92）：紫色渐变 DMG 安装背景图，左侧标示 STEP 1 Right click 配鼠标右键图标，中间为空白拖放框，右侧标示 STEP 2 Click "Open" 配光标点击图标](../../../../assets/samples/macos/a26a6c688c92_dmg_background.png)

#### 阶段 3：端内强迫交互与假密码框凭据诱导

* **行为序列与强迫交互**：
  1. 非系统认证宿主进程弹出仿冒 macOS `System Preferences` 或应用更新助手的原生样式模态密码框（控件树文本完整可读，窗口标题与橙色挂锁图标均模仿系统授权框）。
  2. 弹窗仅保留单一蓝色 `Continue` 按钮，完全剥离 `Cancel` 取消按钮，使用户无法正常退出该模态对话框。
  3. 后台利用系统命令（如 `dscl . -authonly`）校验输入的开机口令；若输入错误或超时未输入，弹窗在 `0ms` 内原位重弹同款单按钮窗口，直至获取正确的 macOS 登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗标题冒充 `System Preferences` / 应用更新助手，提示用户输入 macOS 登录密码以继续。
>
> **【同序列参考弹窗界面文案（源自本机实测参照截图）】**
> * 标题栏：`"System Preferences"`（系统偏好设置）
> * 提示语：`"Required Application Helper. Please enter password for continue."`（需要应用助手。请输入密码以继续。）
> * 按钮：`"Continue"`（继续，无取消按钮）

![阶段 3 实景（本机实拍 · 同行为序列真实参照）：剥离取消键的单按钮 System Preferences 假密码框，显示橙色挂锁图标、Required Application Helper. Please enter password for continue. 提示语与单一蓝色 Continue 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

#### 阶段 4：口令校验与凭据收割

* **行为序列与强迫交互**：
  1. 受害者在连续弹窗阻塞下输入本机登录密码并点击 `Continue`，恶意程序通过口令校验后终止重弹循环。
  2. 攻击者记录真实开机口令并借此获取更高访问能力，完成对受感染 macOS 主机的凭据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **前置图形引导绕过特征**：实样 `.dmg` 内嵌高清背景引导图（`a26a6c688c92_dmg_background.png`），通过视觉化两步指示（`STEP 1 Right click` → `STEP 2 Click "Open"`）诱导用户主动以右键菜单触发 Gatekeeper 例外放行，规避双击拦截。
* **容器与静态对抗特征**：内层 `.dmg` 载荷大小 `10,040,088` 字节，相关弹窗字符串经编译期加密或封装于 UDIF 压缩块内，静态扫描未直接暴露明文弹窗句子，需结合动态运行期 UI/控件树分析捕获。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地 MalwareBazaar 实样独立分析档案）。
* **真实下载样本**：
  * 家族归类：`MacStealer-Cluster-c075`（MalwareBazaar 来源样本）
  * 完整 SHA-256：`a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c075_a26a6c688c92_a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c075_a26a6c688c9247b1.dmg`
  * 本地核验落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_a26a6c688c9247b1\a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92.dmg`（归档 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a26a6c688c9247b1aec830e9b9ec88c028bdf9b437c68b120fb83a1e12ce5e92.zip`）
* （本篇为本地归档 MalwareBazaar 单包实样分析，原旧档案未附带外部权威网页报告 URL）
* 样本归档来源：MalwareBazaar（本地已核验原始归档与内层载荷）
