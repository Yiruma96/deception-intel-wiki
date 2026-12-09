# [sample] Windows_202209_Dridex_Order6405138602_ChrWMICCreate_Rundll32GetXMLObject_VBS_859a131b（采购单 VBS 脚本混淆与 WMI 脱链加载银行木马）

* **攻击类型**：Windows 脚本投递与银行木马加载（WSH/VBS Dropper · 商业采购单社工伪装与 WMI 父进程脱链执行）
* **活跃时间与地区**：2022-09-13（MalwareBazaar 首次捕获） · 具体受害地区、发案量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装载体 `Order 6405138602.vbs`（VBScript，3,974 字节，无 UI 界面） · 恶意家族 `Dridex`（`Dridex-WMICRundll32-VBS`） · 投放目标路径 `C:\ProgramData\ynigger.bin` · 调用导出函数 `GetXMLObject`（经 `wmic` 派生 `rundll32.exe` 加载） · 外联下载信道：硬编码 3 组第三方 chat CDN 附件下载链接（分析已脱敏） · 实样 SHA-256：`859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da`（MD5：`c605ddc843ec959b4f075fc993901434`） · 原始加密归档 SHA-256：`a1be2a8af6e77e41346e3603f76954bd8d2c954cdd392168c4fb1e20fb63afbb` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Dridex-WMICRundll32-VBS_859a131b0865_859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Dridex-WMICRundll32-VBS_859a131b0865317e.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借采购订单编号文件名伪装投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意 VBScript 投递器命名为 `Order 6405138602.vbs`，利用企业财务与采购环节高频接触的“采购单（Order）”文档主题诱导目标用户双击运行。
  2. 该样本属无交互界面的静默投递器，脚本字节内未包含任何密码输入弹窗或钓鱼网页界面。
* **真实诱骗原话 / 界面文案**：

> **【伪装载体文件名】**
> * `"Order 6405138602.vbs"`（模拟采购订单编号的脚本文件名）

#### 阶段 2：域环境核验与无弹窗静默触发

* **行为序列与强迫交互**：
  1. 受害者双击运行脚本后，系统由 Windows Script Host（`wscript.exe`）接管解析。
  2. 脚本首先通过 `Wscript.Shell` 展开环境变量 `%USERDOMAIN%` 与 `%LOGONSERVER%` 并做小写比对，仅在两者不等（即处于企业域控环境而非独立工作组）时继续执行后续投递逻辑，借此过滤部分单机分析沙箱。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程拉取伪 `.bin` 载荷并落盘至 `ProgramData`

* **行为序列与强迫交互**：
  1. 脚本利用 `Scripting.FileSystemObject` 检查 `C:\ProgramData\ynigger.bin` 是否已存在，若缺失则依次遍历硬编码的 3 组第三方 CDN 附件下载链接。
  2. 通过 `MSXML2.ServerXMLHTTP.6.0` 发起同步 `GET` 请求；当返回 HTTP 状态码为 `200` 且响应体长度大于 `2000` 字节时，调用 `ADODB.Stream` 以二进制模式将载荷写入 `C:\ProgramData\ynigger.bin`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：WMI 进程脱链拉起 `Dridex` 核心 DLL 窃密

* **行为序列与强迫交互**：
  1. 载荷落盘成功后，脚本调用 `Wscript.Shell.Exec` 执行拼接后的 `wmic process call create` 命令，由系统 WMI 服务进程 `WmiPrvSE.exe` 脱链派生 `rundll32.exe`，切断 `wscript.exe` 与恶意载荷间的直接父子进程关联。
  2. `rundll32.exe` 加载扩展名伪装为 `.bin` 的二进制载荷并调用导出函数 `GetXMLObject`，进而激活 `Dridex` 银行木马实施浏览器注入与企业网银凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **字符编码拼接混淆与进程脱链骨架（实测提取自 `859a131b...vbs`，3,974 字节）**：
  * 样本通过 `Chr()` 数值编码与短字符片段拼接隐藏敏感对象名、目录路径及命令行参数（如 `Wscript.Shell`、`MSXML2.ServerXMLHTTP.6.0`、`ADODB.Stream` 与 `wmic process call create`），并设置域环境前置判断与非 `.dll` 后缀伪装：
```text
Environment Gate : LCase(%LOGONSERVER% without '\') <> LCase(%USERDOMAIN%)
Staging APIs     : MSXML2.ServerXMLHTTP.6.0 (GET) -> len > 2000 -> ADODB.Stream
Target Drop Path : C:\ProgramData\ynigger.bin (fake .bin extension)
PID Decoupling   : Wscript.Shell.Exec("wmic process call create 'rundll32[.]exe C:\ProgramData\ynigger.bin GetXMLObject'")
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地脚本样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与原始信息**：`live_malwarebazaar` · 原始样本名 `Order 6405138602.vbs` · 捕获日期 `2022-09-13`
  * **SHA-256（实样）**：`859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da`（MD5：`c605ddc843ec959b4f075fc993901434`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Dridex-WMICRundll32-VBS_859a131b0865_859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Dridex-WMICRundll32-VBS_859a131b0865317e.vbs`
  * **本地历史归档样本路径**：[859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/859a131b0865317e/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.vbs)
