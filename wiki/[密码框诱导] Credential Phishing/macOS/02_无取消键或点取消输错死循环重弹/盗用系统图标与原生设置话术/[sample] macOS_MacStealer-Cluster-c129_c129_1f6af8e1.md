# [sample] macOS MacStealer-Cluster-c129（1f6af8e1）DMG 载体假系统偏好设置密码框窃密样本

* **攻击类型**：密码框诱导 · 仿冒 macOS 系统偏好设置（`System Preferences`）无退路模态密码框窃密
* **活跃时间与地区**：活跃时间与地理分布未披露（来源于本地 macOS 恶意样本数据集 / MalwareBazaar 归档）
* **涉事软件与样本**：恶意家族 `MacStealer-Cluster-c129` · 伪装形态为 `System Preferences` / 应用更新助手 · 载荷文件 `1f6af8e1e04288ce01039927d7f693c38af78378718138702edc68cf3fa6979c.dmg`（`9,166,910` 字节）· SHA-256 `1f6af8e1e04288ce01039927d7f693c38af78378718138702edc68cf3fa6979c` · 样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c129_1f6af8e1e042_1f6af8e1e04288ce01039927d7f693c38af78378718138702edc68cf3fa6979c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c129_1f6af8e1e04288ce.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：DMG 镜像投递与挂载触发

* **行为序列与强迫交互**：
  1. 攻击者以伪装更新包 DMG 磁盘映像形态投递 `1f6af8e1e04288ce01039927d7f693c38af78378718138702edc68cf3fa6979c.dmg`。
  2. 受害者双击挂载 DMG 磁盘映像并启动内层伪装应用，进入口令诱导环节。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：假系统密码框弹出与无退路循环索密

* **行为序列与强迫交互**：
  1. 载荷运行后，由非系统认证宿主在桌面弹出仿 `System Preferences` 样式的原生/脚本模态密码框。
  2. 弹窗移除 `Cancel` 取消按钮，仅保留单一蓝色 `Continue` 或 `OK` 按钮，限制用户中止操作。
  3. 一旦用户输入超时或未通过密码校验，弹窗即原位循环重弹，持续施压直至取得真实 macOS 开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗标题冒充 `System Preferences` / 应用更新助手，提示用户输入 macOS 登录密码以继续操作。
>
> **【同行为序列参考界面文案】**
> * `"Required Application Helper. Please enter password for continue."`（“需要应用辅助程序。请输入密码以继续。”）
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 2 实景（同序列真实界面参照）：System Preferences 灰色弹窗，左侧为橙色系统挂锁图标，提示 Required Application Helper. Please enter password for continue.，下方为空白密码输入框与单一蓝色 Continue 按钮，无 Cancel 取消键。](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 2 实景（同序列单按钮变体参照）：灰色圆角系统模态框，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为 Password 输入框与单一 OK 按钮，同样缺少 Cancel 取消键。](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：开机口令获取与本地窃密收割

* **行为序列与强迫交互**：
  1. 受害者输入开机口令并提交通过后，重弹循环停止。
  2. 恶意程序采集登录凭据并推进后续窃密流程；现有本地静态分析未披露该单包的 C2 地址与回传通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态封装与对抗边界**：该样本外层为 `9,166,910` 字节的 `.dmg` 镜像（UDIF 压缩块结构），内层字符串经过编译期加密或封装于压缩块内，静态扫描未直接暴露明文弹窗句子，需在运行期界面与控件树层捕获。
* **UI 与交互机制特征**：同序列弹窗借助系统原生对话框或 `osascript` / AppKit 控件渲染，控件树文本完整可读，核心交互对抗特征为「非系统认证宿主 + 零取消按钮 + 密码框 + 输错/超时循环重弹」。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本地单包实测独立剖析档案（关联专题：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`，无外部独立网页报告 URL）
* **真实下载样本**：
  * MalwareBazaar 本地归档样本，完整 SHA-256：`1f6af8e1e04288ce01039927d7f693c38af78378718138702edc68cf3fa6979c`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Cluster-c129_1f6af8e1e042_1f6af8e1e04288ce01039927d7f693c38af78378718138702edc68cf3fa6979c.zip`
  * 样本总库路径（解包载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Cluster-c129_1f6af8e1e04288ce.dmg`
  * 本地解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\extra_1f6af8e1e04288ce\1f6af8e1e04288ce01039927d7f693c38af78378718138702edc68cf3fa6979c.dmg`
