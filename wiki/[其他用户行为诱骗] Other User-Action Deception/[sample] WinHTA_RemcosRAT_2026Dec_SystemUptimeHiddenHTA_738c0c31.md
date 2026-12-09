# [sample] RemcosRAT 伪装 System Uptime 五重隐身属性 HTA 样本（Cleanest.hta · 738c0c31）

* **攻击类型**：Windows HTA（`mshta.exe`）隐身窗口投递 · 伪装系统工具名称（`System Uptime`）与五重无界面隐藏属性配置
* **活跃时间与地区**：2026-12-05（MalwareBazaar 归档首次捕获；与同日高熵变体 `0770df32` 同期收录） · 具体波及地区、受害数量与涉案金额未在原档案披露
* **涉事软件与样本**：原始归档文件名 `Cleanest.hta`（7,664 字节，20 行） · 情报归属家族 `RemcosRAT` · HTA 应用伪装名称 `System Uptime`（`ID="SystemUptime"`、`APPLICATIONNAME="System Uptime"`、`<title>System Uptime</title>`） · 未见明文 C2 URL · 样本 SHA-256：`738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962`（归档 ZIP SHA-256：`6722d7b44640f3b3fa0043d8ba26aa0faf4f0baefb4581edadf4919a98c861c2`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_738c0c3109d8_738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_738c0c3109d8dc74.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以系统清理与运行时间工具外观诱导启动

* **行为序列与强迫交互**：
  1. 样本归档元数据记录原始文件名为 `Cleanest.hta`（7.66 KB），配合轻量级 HTA 形态诱导用户或测试流程由 `mshta.exe` 打开执行。
* **真实诱骗原话 / 界面文案**：原文未披露外层投递话术。

#### 阶段 2：`<HTA:APPLICATION>` 五重隐身属性与系统名称伪装

* **行为序列与强迫交互**：
  1. 文档首部在 `<HTA:APPLICATION>` 标签中将内部标识与显示名称伪装为 `System Uptime`，并同时设置 `BORDER="none"`、`CAPTION="no"`、`SHOWINTASKBAR="no"`、`WINDOWSTATE="minimize"` 与 `SYSMENU="no"` 五项隐藏属性。
  2. 文档 `<body></body>` 为完全空白，使 `mshta.exe` 在执行期间既不在桌面渲染界面，也不在任务栏与系统菜单中暴露痕迹。
* **真实诱骗原话 / 界面文案**：

> **【HTA 应用与窗口标题伪装元数据（提取自本地样本第 1–12 行）】**
> * `APPLICATIONNAME="System Uptime"` / `<title>System Uptime</title>`（系统运行时间）

#### 阶段 3：`<script>` 区域纯空白填充与实样载荷边界

* **行为序列与强迫交互**：
  1. 对本地落盘 `7,664` 字节实体进行逐字节核查表明，第 13–16 行 `<script language="JavaScript">` 与 `</script>` 标签之间实际仅包含 `7,349` 个纯 ASCII 空格字符（`0x20`）与 `3` 组换行符，未保留任何可执行 JavaScript 下载或进程启动语句。
  2. 静态边界说明：当前磁盘实样不包含密码输入框、可见弹窗、外联 URL 或可还原的二阶段代码，仅呈现“五重隐身属性 + 伪装名称”的 HTA 壳体模板特征，`RemcosRAT` 家族归属依据样本库情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **五重隐身 `<HTA:APPLICATION>` 壳体模板与空白脚本填充（提取自本地实样 `738c0c31...hta`）**：
  * 全文共 20 行、`7,664` 字节；头部声明完整五重隐身属性与 `System Uptime` 伪装名，脚本标签内部经字节核查为纯空白填充：
```html
<HTA:APPLICATION 
    ID="SystemUptime"
    APPLICATIONNAME="System Uptime"
    BORDER="none"
    CAPTION="no"
    SHOWINTASKBAR="no"
    WINDOWSTATE="minimize"
    SYSMENU="no"
>
<html>
<head>
<title>System Uptime</title>
<script language="JavaScript">
<!-- 内含 7,349 字节纯 ASCII 空格 (0x20) 及 3 组换行，无可执行语句 -->
</script>
</head>
<body>
</body>
</html>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **来源池与元数据**：`MalwareBazaar_Live_2026` · 家族 `RemcosRAT` · 原始归档名 `Cleanest.hta` · 首次捕获 `2026-12-05`
  * **SHA-256**：`738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962`（加密归档包 SHA-256：`6722d7b44640f3b3fa0043d8ba26aa0faf4f0baefb4581edadf4919a98c861c2`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_738c0c3109d8_738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_738c0c3109d8dc74.hta`
  * **本地历史归档路径**：[738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/738c0c3109d8dc74/738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.hta)
