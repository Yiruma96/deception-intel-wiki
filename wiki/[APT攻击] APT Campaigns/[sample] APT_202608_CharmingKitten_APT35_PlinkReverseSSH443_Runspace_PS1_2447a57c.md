# [sample] APT 2026-08 伊朗 CharmingKitten（APT35）iis.ps1（伪装系统服务路径的 443 端口反向隧道与 Runspace 守护实样）

* **攻击类型**：APT 国家级持久化与隐蔽通信（伪装系统服务路径 · PowerShell 443 端口反向 SSH 隧道与双 C2 容灾保活）
* **活跃时间与地区**：2026-08-10（首次捕获，`live_malwarebazaar`） · Windows 平台（未限定特定地区） · 原旧档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：伪装执行路径 `C:\ProgramData\Microsoft\Diagnostic\Java Update Services.exe`（实为改名 Plink SSH 工具）；恶意家族 `CharmingKitten-APT35-Tunnel`（情报标签：`104-236-230-184, charmingKitten, greenspile-com, opendir, ps1, WsgiDAV`；挂载父页 `[[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]]`）；原始文件名 `iis.ps1`（`21,076` 字节）；硬编码 C2 IP（已去活）`104[.]236[.]230[.]184` 与 `91[.]224[.]104[.]112`、回环监听端口指标 `hxxp://127[.]0[.]0[.]1:49450/`；SHA-256 `2447a57cee38107f77c46a531095b4fffc5f2af604e945396172b4f3edb9188d`；样本总库路径 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CharmingKitten-APT35-Tunnel_2447a57cee38_2447a57cee38107f77c46a531095b4fffc5f2af604e945396172b4f3edb9188d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CharmingKitten-APT35-Tunnel_2447a57cee38107f.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始入侵后部署隧道持久化脚本（上游入口背景）

* **行为序列与强迫交互**：
  1. 攻击者在通过凭据钓鱼或边缘突破进入内网后，在目标 Windows 主机上部署 `iis.ps1` 作为后台持久化与隧道维持脚本。
  2. 静态核验确认本脚本仅负责隧道建立与保活，不包含任何网页登录框、密码输入框或面向终端用户的 UI 诱导内容，上游钓鱼或投放逻辑位于独立前置阶段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装系统诊断与 Java 更新路径并隐藏执行

* **行为序列与强迫交互**：
  1. 脚本将用于建立隧道的合法 SSH 客户端（Plink）路径伪装指向 `C:\ProgramData\Microsoft\Diagnostic\Java Update Services.exe`，利用看似正常的微软诊断目录与 Java 更新服务名义降低管理员及安全产品的疑虑。
  2. 随后通过 `Start-Process cmd.exe -WindowStyle Hidden` 静默拉起隐藏命令行窗口执行隧道连接命令，避免在受害者桌面弹出可见终端窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（伪装仅体现在本地磁盘目录与可执行文件名字符串层）。

#### 阶段 3：443 端口反向 SSH 隧道穿透与双 C2 容灾保活

* **行为序列与强迫交互**：
  1. 隐藏执行的 Plink 客户端向硬编码控制端发起 `443` 端口反向 SSH 转发连接（开启压缩并将远端端口与本地回环代理端口 `127[.]0[.]0[.]1:49450` / `9090` 映射），以混入企业常见 HTTPS 放行出站流量。
  2. 脚本内置主备双 C2 地址（`104[.]236[.]230[.]184` 与 `91[.]224[.]104[.]112`），在探测连接失败时自动切换备用节点，并利用 PowerShell `Runspace`（`WRunner` / `PRunner`）并发执行及每 `60` 秒循环轮询（`while($true){ Start-Sleep 60 }`）维持隧道长期在线，为后续横向移动提供入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **全明文脚本与通信参数特征**：样本为 `21,076` 字节全明文 PowerShell 脚本（`printable_ratio = 1.0`），静态提取到回环地址指标 `hxxp://127[.]0[.]0[.]1:49450/`，两个公网 C2 IP 以纯 IP 形式硬编码于脚本头部逻辑中；脚本内含自动应答主机指纹确认与内嵌认证参数（出于安全脱敏原则，口令与完整可运行连接指令已做抽象处理）。
* **伪装与并发守护机制**：
  * 路径伪装：`C:\ProgramData\Microsoft\Diagnostic\Java Update Services.exe` 搭配 `-WindowStyle Hidden` 隐藏窗口执行。
  * 并发与守护：利用 `runspacefactory` 创建并发 `Runspace`（`WRunner` / `PRunner`），在 `AddScript` 中延时后重入执行函数，配合主脚本末尾 `60` 秒间隔的无限循环检测与双 C2 失效切换逻辑，实现单脚本持久保活。
  * 归因边界说明：脚本字节本身仅直接暴露双 C2 IP、Plink 隧道参数及内嵌认证逻辑，`CharmingKitten / APT35` 归属来自外部威胁情报标签关联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页 URL（原档案归档来源为 `live_malwarebazaar`，挂载关联事件页：`[[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]]`）。
* **真实下载样本**：
  * 完整 SHA-256：`2447a57cee38107f77c46a531095b4fffc5f2af604e945396172b4f3edb9188d`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CharmingKitten-APT35-Tunnel_2447a57cee38_2447a57cee38107f77c46a531095b4fffc5f2af604e945396172b4f3edb9188d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CharmingKitten-APT35-Tunnel_2447a57cee38107f.ps1`
  * 本地维基归档实样路径：`诱骗类调研wiki/corpus/samples/unpacked/2447a57cee38107f/2447a57cee38107f77c46a531095b4fffc5f2af604e945396172b4f3edb9188d.ps1`
