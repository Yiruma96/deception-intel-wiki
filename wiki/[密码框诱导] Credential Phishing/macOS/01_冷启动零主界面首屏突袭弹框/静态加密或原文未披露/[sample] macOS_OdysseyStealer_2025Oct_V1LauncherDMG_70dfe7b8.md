# [sample] macOS 平台 `OdysseyStealer v1` 极简 `Launcher.dmg` 容器引导与密码框窃密样本分析

* **攻击类型**：密码框诱导 · 极简无签名 `Launcher.dmg` 绕过 Gatekeeper 引导 + 前置模态密码框窃密
* **活跃时间与地区**：2025-10-13 首次捕获 · 面向搜索广告与 ClickFix 等通道触达的 macOS 终端用户；具体发案数与涉案金额原归档未披露
* **涉事软件与样本**：
  * 恶意家族：`OdysseyStealer`（`Odyssey`）
  * 投递文件名：`Launcher.dmg`
  * 签名标识与授权：DMG 无内嵌证书（`certs=[]`）；内层 3 个 `Launcher` Mach-O 均采用 Ad-Hoc 签名 `signing_id="Launcher-5555494484705559c0ce438cb5e55e146f88ac9c"`（`adhoc=true`、`certs=[]`、`entitlements=[]`）
  * 载荷形态与体积：zlib 压缩极简 DMG 容器（284,770 字节 / 284.8 KB；解压后文件系统 1,255,424 字节）
  * 核心 SHA-256：`70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47`
  * 归档包 SHA-256：`dfb3d542734b038c7cd58a5046fc3e4331bb7fff21d23a6f7f501ca510d8bae7`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_70dfe7b8c2b4_70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_70dfe7b8c2b45016.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简 `Launcher.dmg` 挂载与右键绕过 Gatekeeper 引导

* **行为序列与强迫交互**：
  1. 攻击者通过搜索广告及 ClickFix 等社会工程渠道分发仅 284.8 KB 的极简镜像 `Launcher.dmg`（与同批俄罗斯语系 MaaS 分发模板高度趋同）。
  2. DMG 内无任何安装脚本（`plists=[]`、`scripts=[]`），完全依赖挂载后的可视化背景图（静态实测 `has_bg_image=true`）引导用户手工操作。
  3. 挂载窗口直接给出两步式操作卡片，诱导用户对着右侧目标应用图标执行「右键 -> 点击 Open（打开）」，以此手动绕过 Gatekeeper 对未签名/Ad-Hoc 应用的默认拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 背景图实提界面文案（SHA-256: `70dfe7b8c2b4`）】**
> * `"1 step / Right click"`（“第 1 步：右键点击”）
> * `"2 step / Click “Open”"`（“第 2 步：点击‘打开’”）

![阶段 1 实景（本样本实提 DMG 背景图）：浅色安装背景左侧列有 "1 step Right click" 与 "2 step Click 'Open'" 两张引导卡片，灰色弧形箭头指向右侧应用占位圆角方块](../../../../assets/samples/macos/70dfe7b8c2b4_dmg_background.png)

#### 阶段 2：极简 `Launcher` 触发前置系统风格密码弹窗

* **行为序列与强迫交互**：
  1. 用户按引导右键打开 `Launcher` 后，内层剥离型 Mach-O 仅保留 `_system` 导入函数，在同家族典型动态执行流中通过 `system()` 调用 `osascript` 弹出隐藏输入的系统风格模态密码框。
  2. 窗口标题与文案伪装为安装器或系统配置校验，要求用户输入本地账户密码以继续“安装或验证”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 界面以安装器或系统验证名义要求输入密码才能完成安装（注：本样本 Mach-O 静态字符串与 `dmg_strings` 中无明文弹窗文案，该口径依据 `OdysseyStealer` 家族行为归档记录）。

![阶段 2 实景（同序列界面参照）：启动后前置弹出的系统偏好设置风格模态密码框，显示橙色挂锁图标及提示 "System Preferences wants to make changes. Type your password to allow this."，下方附密码框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：二阶段窃密体拉取与钥匙串/凭据收割

* **行为序列与强迫交互**：
  1. 在同家族动态链路中，用户提交口令进入所谓“验证通过”流程后，启动器随即解密或从远端按需拉取二阶段 `OdysseyStealer` 窃密载荷。
  2. 载荷在后台批量收集系统钥匙串、浏览器保存凭据及加密货币钱包数据，并打包经 HTTP(S) 外传至 C2 服务器（具体域名与载荷未以明文形式滞留在本容器静态节区）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假「应用已损坏建议推出映像」尾窗掩护

* **行为序列与强迫交互**：
  1. 凭据收集与外传完成后，同序列 macOS 窃密器在前台抛出伪造的系统损坏警告弹窗，声称镜像内的应用已损坏无法打开并提示「推出磁盘映像」，诱导受害者点击退出并消除对后台窃密行为的怀疑。
* **真实诱骗原话 / 界面文案**：原文未提取到本单样本静态尾窗报错文本；同序列退场掩护弹窗见下方参照截图。

![阶段 4 实景（同序列界面参照）：窃密收割后抛出的假损坏报错尾窗，黄色三角警告图标提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **轻型 zlib DMG 容器封装**：原始 DMG 体积仅 284,770 字节，文件头呈 `78 da` zlib 压缩流（块类型含 `0x80000005`），解压后文件系统体积 1,255,424 字节，自带诱导拖拽/右键打开背景图（`has_bg_image=true`），但 `plists=[]`、`scripts=[]`，镜像本身不附带安装脚本。
* **内层三切片 `Launcher` 载荷**：容器内共检出 3 个 Mach-O 切片（`x86_64` × 2、`arm64` × 1），统一采用 Ad-Hoc 签名：`signing_id="Launcher-5555494484705559c0ce438cb5e55e146f88ac9c"`、`adhoc=true`、`certs=[]`、`entitlements=[]`。
* **极简剥离符号表**：三个内层 Mach-O 符号表各自仅含 15–16 项符号，`objc_classes` 与 `objc_methods` 均为空，导入符号仅存 `_system`，无硬编码明文 URL、脚本或弹窗文本，呈现高度精简的外壳投递特征（`system()` 外调系统命令启动 `osascript` 与后续载荷）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告 URL；关联事件档案：`[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场`；来源池：`MalwareBazaar_MacLocal`（情报标签：`dmg, macOS, OdysseyStealer, v1`）
* **真实下载样本**：
  * 实样 SHA-256：`70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47`（归档 SHA-256：`dfb3d542734b038c7cd58a5046fc3e4331bb7fff21d23a6f7f501ca510d8bae7`）
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_70dfe7b8c2b4_70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_70dfe7b8c2b45016.dmg`
  * 本地语料解包路径：`corpus/samples/unpacked/70dfe7b8c2b45016/70dfe7b8c2b450163fdad5dbc859be18e6e588d0cdb046e1b7e08d472b5ddc47.dmg`
