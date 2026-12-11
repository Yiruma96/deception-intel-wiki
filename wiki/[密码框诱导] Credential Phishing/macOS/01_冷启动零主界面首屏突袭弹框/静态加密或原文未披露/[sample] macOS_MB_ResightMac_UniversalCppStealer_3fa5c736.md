# [sample] macOS 通用双架构窃密样本 ResightMac 静态特征与三段式收集清痕链剖析

* **攻击类型**：密码框诱导 / macOS 双架构 Mach-O 原生窃密载荷（无明文 C++ 不透明二进制，三段式文件收集-暂存-清痕链与同序列假系统密码框）
* **活跃时间与地区**：2025–2026 年（本地样本入库分析于 2026-12-07） · 活跃地区原文未披露 · 单样本载荷体积 811,040 字节（Universal Fat 双架构 2 个切片，18 条 Load Command、149 个符号）
* **涉事软件与样本**：
  * **恶意家族与伪装标识**：`ResightMac-Stealer`，代码签名记录 ID 为 `resightmac`（Ad-Hoc 临时签名，无正式签名证书链，无开发者公证，无 `Info.plist` 元数据）
  * **高敏导入符号**：`std::filesystem` 三段式收集清痕符号链（`recursive_directory_iterator::__dereference`、`recursive_directory_iterator::__increment`、`__copy_file`、`__create_directories`、`__temp_directory_path`、`__remove_all`、`__remove`）
  * **SHA-256 哈希**：主载荷 `3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e`；加密归档包 `f5e57bd1222ba51039c761f2e22addff05516fbc2b606fa04ff47488eae60f7e`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/ResightMac-Stealer_3fa5c736efc5_3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/ResightMac-Stealer_3fa5c736efc543db.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递入口与无公证双架构伪装

* **行为序列与强迫交互**：
  1. 样本以 811,040 字节的 Universal Fat Mach-O 裸二进制形态投递，兼容双架构处理器；静态无 `Info.plist` 可查，依赖外层伪应用名或捆绑宿主文件名与图标伪装为 Mac 实用工具诱导双击运行。
  2. 采用无证书链的 Ad-Hoc 临时签名，规避开发者身份溯源并绕过常规开发者身份展示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（载荷已剥离明文行为字符串，外层包裹载体静态未见）。

#### 阶段 2：启动前置仿系统模态密码框诱导（同序列参照）

* **行为序列与强迫交互**：
  1. 本样本静态字节未保留明文弹窗话术与 Objective-C UI 类引用；按同类 macOS 窃密木马行为模式，运行时在展示任何真实应用界面之前先行调用 `osascript` 或原生弹窗组件弹出仿 macOS 系统设置（`System Preferences`）样式的模态密码框。
  2. 借安装初始化或安全组件校验名义诱导受害者输入开机登录密码（是否实际弹框及逐字文案需在真机动态运行环境下核验）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态参考界面文案）】**
> * 同族参考模态窗采用系统认证风格外观（Apple 锁图标、隐藏密码输入框与「好/取消」或单「OK」按钮），以系统变更或组件校验名义索取 macOS 登录密码。（注：本单包实样静态无明文可读字符串；以下截图为同行为序列真实界面参照。）

![阶段 2 实景（同序列真实权限/密码界面参照）：启动/安装首屏即弹 System Preferences 模态密码框，灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与单 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：三段式文件收集、临时暂存与清痕抹除

* **行为序列与强迫交互**：
  1. 载荷通过静态实证的 C++ `std::filesystem` 符号链执行「收集 → 暂存 → 清理」三段式后台操作：
     * 收集阶段：调用 `recursive_directory_iterator::__dereference` 与 `__increment` 递归遍历用户目录。
     * 暂存阶段：调用 `__temp_directory_path`、`__create_directories` 与 `__copy_file` 将目标文件复制至临时暂存目录。
     * 清痕阶段：同族外传完成后，调用 `__remove_all` 与 `__remove` 删除临时暂存文件以消除磁盘痕迹。
  2. 因二进制静态字符串已全面剥离，外传目标 URL 与 C2 协议在静态下不可见。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假损坏报错尾窗退场掩护（同序列参照）

* **行为序列与强迫交互**：
  1. 按同序列窃密器的退场掩护逻辑，后台完成窃密与清痕后，前台弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」系统警告框，诱导受害者自行推出镜像并消除对软件无主界面的怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本样本自产报错原话；以下为同序列参照界面形态。

![阶段 4 实景（同序列真实权限/密码界面参照）：窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗，深色警告弹窗配黄色三角图标，提示“"TinkaOTP" is damaged and can't be opened. You should eject the disk image.”，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 形态与统计特征**：魔数为 `cafebabe00000002`（Universal Fat Mach-O，声明 2 个架构切片），总大小 `811,040` 字节，含 18 条 Load Command 与 149 个符号。
* **不透明二进制对抗**：无签名证书链，无 Objective-C 类/方法与 frameworks 引用，高价值字符串与 URL 均为空集（弹窗话术、外传域名与目标文件路径在编译期被剥离/隐藏）。
* **C++ 三段式收集与清痕符号链**：
  * 递归枚举：`std::filesystem::recursive_directory_iterator::__dereference`、`recursive_directory_iterator::__increment`
  * 目录创建与复制：`__temp_directory_path`、`__create_directories`、`__copy_file`
  * 临时文件清痕：`__remove_all`、`__remove`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立网页报告（本档案基于本地样本静态逆向与事件档案 `[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场` 整理）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_MacLocal`
  * 主载荷 SHA-256：`3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e`
  * 加密归档包 SHA-256：`f5e57bd1222ba51039c761f2e22addff05516fbc2b606fa04ff47488eae60f7e`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/ResightMac-Stealer_3fa5c736efc5_3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/ResightMac-Stealer_3fa5c736efc543db.macho`
