# [sample] VIPKeylogger 伪 BOM 编码欺骗与多语种变量切片批处理样本（DOTHK054334567890000LP.bat · 983995d1）

* **攻击类型**：Windows 批处理对抗混淆与内嵌载荷投递 · UTF-8 伪造 UTF-16 BOM（`ÿþ`）编码错位、多语种 Unicode 环境变量切片与伪证书块包裹归档
* **活跃时间与地区**：2026-12-03（MalwareBazaar 归档首次捕获） · 具体波及地区、受害数量与涉案金额未在原档案披露
* **涉事软件与样本**：原始归档文件名 `DOTHK054334567890000LP.bat`（2,211,827 字节，31,756 行） · 情报归属家族 `VIPKeylogger` · 首部伪 BOM 字节序列 `c3 bf c3 be`（UTF-8 字面 `ÿþ`）与亚美尼亚/希腊/西里尔混合变量 `ԻLПQԼ` · 尾部内嵌 Base64 编码 ZIP 条目（含 `chrome_elf.dll`、`vcruntime140.dll`）及伪 `-----END CERTIFICATE-----` / `END_F3` 标记 · 未见明文 C2 URL · 样本 SHA-256：`983995d1244705e312ad774a2fb716eba45adb33bc9e8b33468a086b9df69b7c`（归档 ZIP SHA-256：`86455e5cfabe79cce5b37042ccbf961e5cc31320fb2a166ced6a3e4cbdb7f9fa`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger_983995d12447_983995d1244705e312ad774a2fb716eba45adb33bc9e8b33468a086b9df69b7c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger_983995d1244705e3.bat`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：单据编码风格文件名诱导用户触发

* **行为序列与强迫交互**：
  1. 样本归档元数据记录原始投递文件名为 `DOTHK054334567890000LP.bat`（2.21 MB），采用类似货运提单或内部单据编号的命名诱导收件人打开。
* **真实诱骗原话 / 界面文案**：原文未披露邮件或消息投递话术。

#### 阶段 2：首字节伪 BOM 构造诱发解析器编码错位

* **行为序列与强迫交互**：
  1. 文件最前 4 字节为 `c3 bf c3 be`（即 UTF-8 编码的字面字符 `ÿþ`，用于视觉模拟 UTF-16 LE BOM `FF FE`），紧随 `&@cls&@set "ԻLПQԼ=..."`。
  2. 常规文本查看器或静态网关易将其误判为损坏文本或 UTF-16 乱码，而 `cmd.exe` 在首段 `ÿþ` 报错后仍沿 `&` 命令分隔符执行 `@cls` 清屏并继续赋值。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多语种环境变量切片重组与 2.21 MB 体积膨胀

* **行为序列与强迫交互**：
  1. 脚本主段跨越 3.17 万行，将基础字符表赋予亚美尼亚/西里尔混合变量 `ԻLПQԼ`，并在命令区通过 `%ԻLПQԼ:~N,1%` 切片逐字符还原指令。
  2. 其间穿插大量由亚美尼亚文、希腊文、西里尔文与拉丁字母混编的未定义伪变量（如 `%%...%%`），利用批处理自动忽略空未定义变量的特性实现高度抗静态分析的 2.21 MB 膨胀体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：伪证书结尾包裹内嵌运行库归档与静态边界

* **行为序列与强迫交互**：
  1. 文件尾部附带 Base64 编码压缩包中央目录片段（可识别出 `chrome_elf.dll` 与 `vcruntime140.dll` 文件名记录），并借 `-----END CERTIFICATE-----` 与 `END_F3` 标记伪装成证书区块。
  2. 静态边界说明：本地实样中未见密码输入框、网页登录框或明文 C2 URL，完整还原后内层执行行为未静态展开，`VIPKeylogger` 家族归属依据样本库情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **UTF-8 伪 BOM 起头、多语种切片与伪证书尾块结构（提取自本地实样 `983995d1...bat`）**：
  * 首字节魔数 `c3 bf c3 be` 后紧接 `&@cls&@set`，主体利用跨语种字符切片与未定义伪变量拼装，末尾嵌入伪装为证书文本的 Base64 压缩包片段（以下仅展示脱敏结构锚点）：
```text
Magic (Hex) : c3 bf c3 be 26 40 63 6c 73  (UTF-8 字面 "ÿþ&@cls")
Line 1      : ÿþ&@cls&@set "ԻLПQԼ=<字符索引表省略>"
Slice Token : %ԻLПQԼ:~37,1% + 大量未定义伪变量 %%<亚美尼亚/希腊/西里尔字符>%%
Tail Marker : <Base64 ZIP 中央目录含 chrome_elf.dll / vcruntime140.dll>
              -----END CERTIFICATE-----
              END_F3
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **来源池与元数据**：`MalwareBazaar_Live_2026` · 家族 `VIPKeylogger` · 原始归档名 `DOTHK054334567890000LP.bat` · 首次捕获 `2026-12-03`
  * **SHA-256**：`983995d1244705e312ad774a2fb716eba45adb33bc9e8b33468a086b9df69b7c`（加密归档包 SHA-256：`86455e5cfabe79cce5b37042ccbf961e5cc31320fb2a166ced6a3e4cbdb7f9fa`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VIPKeylogger_983995d12447_983995d1244705e312ad774a2fb716eba45adb33bc9e8b33468a086b9df69b7c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VIPKeylogger_983995d1244705e3.bat`
  * **本地历史归档路径**：[983995d1244705e312ad774a2fb716eba45adb33bc9e8b33468a086b9df69b7c.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/983995d1244705e3/983995d1244705e312ad774a2fb716eba45adb33bc9e8b33468a086b9df69b7c.bat)
