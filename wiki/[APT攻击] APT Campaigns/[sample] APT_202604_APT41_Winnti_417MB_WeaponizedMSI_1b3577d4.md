# [sample] APT41（Winnti）4.17 MB 武器化 MSI 安装包实样（luomaÕôìÕ¦ö.msi）

* **攻击类型**：APT 供应链与定向投毒（伪装软件安装包 `.msi` 投递与 OLE2 容器隐匿载荷）
* **活跃时间与地区**：2026-04-25 情报标注首次捕获 · 东亚背景组织 `APT41`（Winnti / Wicked Panda）关联样本，针对政务、通信与科技供应链目标（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装载体 `luomaÕôìÕ¦ö.msi`（Windows 安装包 `msi`，`4,177,920` 字节 / 约 4.17 MB，魔数 `0xd0cf11e0`）；威胁组织 `APT41`（Winnti / Wicked Panda），家族标签 `APT41-Winnti-MSI`（情报标签：`QuasarRAT`；同系活动关联 `ShadowPad` / `Winnti` 后门）；SHA-256 `1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT41-Winnti-MSI_1b3577d4ef4e_1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT41-Winnti-MSI_1b3577d4ef4e5539.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装软件安装包投递

* **行为序列与强迫交互**：
  1. 攻击者以软件安装包或系统补丁形态向政务、通信与科技供应链目标投递 4.17 MB 安装文件 `luomaÕôìÕ¦ö.msi`（文件名带有东亚多字节字符编码痕迹），诱导运维或业务人员执行安装。
* **真实诱骗原话 / 界面文案**：

> **【伪装安装包文件名】**
> * `luomaÕôìÕ¦ö.msi`

#### 阶段 2：诱导双击调用 Windows Installer 解析

* **行为序列与强迫交互**：
  1. 目标双击 `.msi` 文件后，操作系统调用 `msiexec.exe` 解析内部 OLE2 安装数据库与嵌入式二进制流。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐蔽载荷释放与持久化驻留

* **行为序列与强迫交互**：
  1. 依据情报归类，安装流程用于在终端释放并加载远控或定制后门（情报标签含 `QuasarRAT`，同系活动常见 `ShadowPad` / `Winnti` 系列）以建立隐蔽持久化通道（注：样本在静态字节层呈不透明 OLE2 容器边界，具体释放文件与网络行为需解包安装流或动态运行观测）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **不透明 OLE2 大体积容器边界**：样本实际大小为 `4,177,920` 字节，文件头魔数为标准 OLE2 复合文档头 `0xd0cf11e0`。二进制可打印字符占比为 `0.0`，常规静态字符串扫描无法直接提取内部明文指令、PE 模块或 C2 配置（原始字节扫描中零星命中的 `cvv` 等短字符属二进制噪声，不构成可读文本或凭据表单证据）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507/`
  * 完整 SHA-256：`1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT41-Winnti-MSI_1b3577d4ef4e_1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT41-Winnti-MSI_1b3577d4ef4e5539.msi`
  * 语料库离线归档路径：[1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1b3577d4ef4e5539/1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.msi)
