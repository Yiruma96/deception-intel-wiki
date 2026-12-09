# [sample] QuasarRAT 自校验体积与伪发布头批处理加载样本（UPDATED_SALARY_202627.bat · 15cb8b3b）

* **攻击类型**：Windows 脚本社工投递与混淆加载 · 调薪文档主题文件名诱导、文件体积自校验反篡改及伪 CI/CD 发布头掩护
* **活跃时间与地区**：2026-12-05（MalwareBazaar 归档首次捕获；脚本内伪造发布时间戳 `2026-11-29 13:50:22 UTC`） · 具体波及地区、受害数量与涉案金额未在原档案披露
* **涉事软件与样本**：原始归档文件名 `UPDATED_SALARY_202627.bat`（521,663 字节，1,150 行） · 情报归属家族 `QuasarRAT` · 伪造发布头标识 `Deploy ID: 060b7b70-75b8-471f-99fe-5128ea4c28c9` / `Stage: Release | Channel: Stable` / `BUILD v2.19.742` · 未见明文 C2 URL · 样本 SHA-256：`15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b`（归档 ZIP SHA-256：`a008dd5539c5ca64f85526201f09a1f57baa3f7aa44f2b814cfb2c8be313e341`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QuasarRAT_15cb8b3b7ea7_15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QuasarRAT_15cb8b3b7ea79e8c.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：年终调薪文档命名诱导双击执行

* **行为序列与强迫交互**：
  1. 样本归档元数据记录原始投递文件名为 `UPDATED_SALARY_202627.bat`，利用企业内部年终薪资调整热点诱导办公人员点击运行。
  2. 静态核对说明：本地解包脚本正文未包含薪资或 HR 相关文本，该社会工程主题体现于外部投递文件名元数据。
* **真实诱骗原话 / 界面文案**：原文未披露邮件或消息投递话术。

#### 阶段 2：精确字节体积自校验对抗篡改

* **行为序列与强迫交互**：
  1. 脚本首行关闭回显并启用延迟变量扩展后，立即在第 3 行执行 `if not "%~z0"=="521663" exit /b`，核验自身在磁盘上的字节大小是否严格等于 `521,663` 字节。
  2. 一旦分析人员添加调试注释或动态沙箱对批处理头部插桩导致体积变动，脚本即刻静默退出，阻止后续行为暴露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造工程发布元数据与垃圾指令掩护

* **行为序列与强迫交互**：
  1. 通过体积校验后，脚本在前中段嵌入多组伪造的软件发布与构建注释（包括 UUID 格式 `Deploy ID`、`Release/Stable` 通道声明及版本号），意图将脚本伪装成常规工程部署脚本。
  2. 其间穿插大量冗余 `set /a` 数值赋值、`if exist nul rem fallthrough` 空分支以及 `certutil -hashfile "%ComSpec%" MD5 >nul 2>&1`（仅对系统 `cmd.exe` 计算哈希作良性噪声，未见 `-decode` 或 `-urlcache` 远程下载参数）。
* **真实诱骗原话 / 界面文案**：

> **【伪造 CI/CD 发布头注释（提取自本地样本第 4–6 行与第 194–226 行）】**
> * `"rem Deploy ID: 060b7b70-75b8-471f-99fe-5128ea4c28c9"`（部署标识）
> * `"rem Stage: Release | Channel: Stable"`（阶段：正式发布 | 通道：稳定版）
> * `"rem Timestamp: 2026-11-29 13:50:22 UTC"`（时间戳）
> * `"rem Build configuration loaded from registry"` / `"rem ===== DEPLOYMENT SCRIPT [Release] ====="`（已从注册表加载构建配置 / 部署脚本 [正式版]）

#### 阶段 4：变量拼接调用内嵌编码载荷与静态边界

* **行为序列与强迫交互**：
  1. 在冗余指令掩护后，脚本通过自定义环境变量拼接拉起编码执行原语（`iex $env:...`）并随后以 `exit /b` 结束批处理分支。
  2. 第 352 行起包含内嵌 `[Convert]::FromBase64String(...)` 片段、大段十进制字节数组及末尾伪分段标记 `rem --- segment f5mH-CSrt ---`。
  3. 静态边界说明：内嵌编码载荷未在静态分析阶段展开还原，本地实体无密码框、登录页或明文外联 URL，`QuasarRAT` 家族归属依据样本库情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **精确体积反篡改与伪工程发布头结构（提取自本地实样 `15cb8b3b...bat`）**：
  * 文件头第 3 行执行精确到单字节的体积校验，配合第 4–6 行的伪 CI/CD 注释及高密度垃圾赋值填充 521 KB 体积（以下仅展示脱敏结构锚点）：
```text
@echo Off
SETLOCAL EnableDelayedExpansion EnableExtensions
if not "%~z0"=="521663" exit /b
rem Deploy ID: 060b7b70-75b8-471f-99fe-5128ea4c28c9
rem Stage: Release | Channel: Stable
rem Timestamp: 2026-11-29 13:50:22 UTC
... (大量 set /a 伪赋值、if exist nul 死分支及 certutil -hashfile "%ComSpec%" MD5 噪声)
... (环境变量拼接调用内嵌编码段，后接 Base64 与十进制字节块，末尾附 rem --- segment f5mH-CSrt ---)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **来源池与元数据**：`MalwareBazaar_Live_2026` · 家族 `QuasarRAT` · 原始归档名 `UPDATED_SALARY_202627.bat` · 首次捕获 `2026-12-05`
  * **SHA-256**：`15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b`（加密归档包 SHA-256：`a008dd5539c5ca64f85526201f09a1f57baa3f7aa44f2b814cfb2c8be313e341`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QuasarRAT_15cb8b3b7ea7_15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QuasarRAT_15cb8b3b7ea79e8c.bat`
  * **本地历史归档路径**：[15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15cb8b3b7ea79e8c/15cb8b3b7ea79e8c08cff144b8aca6a3be387e267c177de439e85c8b67af2f8b.bat)
