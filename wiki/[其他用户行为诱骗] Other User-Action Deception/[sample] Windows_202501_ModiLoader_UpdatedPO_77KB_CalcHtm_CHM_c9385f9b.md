# [sample] Windows 2025-01 ModiLoader 采购单更新诱饵 UPDATED_PO_9587483.chm（77 KB ITSF 编译帮助文件内嵌 /calc.htm 实样）

* **攻击类型**：其他用户行为诱骗（B2B 采购单主题 CHM 帮助容器投递与系统工具滥用 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2025-01-21（MalwareBazaar 归档首次捕获；前一日曾见同族采购单样本 `PO_095709_0485685_MQ1940_Order.chm`） · 面向企业商贸与财务桌面用户；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `UPDATED_PO_9587483.chm`（`77,075` 字节，ITSF 编译帮助文件，魔数 `0x49545346`，编译器标识 `HHA Version 4.74.8702`） · 内部嵌入 `/calc.htm`（解压体积 `101,137` 字节） · 情报归属家族 `ModiLoader` / `DBatLoader`（MalwareBazaar 标签：`chm, DBatLoader, ModiLoader`；原档案关联下游窃密载荷为 `FormBook` / `AgentTesla` / `SnakeKeylogger`） · 远端载荷投递链接（已去活）：`hxxps://projectvends[.]org/WPS/PS[.]cmd` · 样本 SHA-256：`c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b`（原始加密归档 ZIP SHA-256：`3bc3a6c39f57216f2cf80b7705071ef37d88645d1a073e2b8d1d061f1bbc3023`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ModiLoader-CHM_c9385f9be9ce_c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ModiLoader-CHM_c9385f9be9ce63aa.chm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：采购订单更新主题伪装与 CHM 容器投递

* **行为序列与强迫交互**：
  1. 攻击者以 B2B 采购订单更新名义投递编译帮助文件 `UPDATED_PO_9587483.chm`，利用商贸往来单据更新的业务紧迫感诱导收件人双击打开。
  2. 采用 `.chm`（ITSF 压缩容器）替代传统的带宏 Office 文档，借以绕过邮件网关或终端侧对 Office 宏的默认拦截策略。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或弹窗界面话术（诱饵仅体现于采购单更新主题文件名 `UPDATED_PO_9587483.chm`）。

#### 阶段 2：`hh.exe` 渲染内嵌页与 `ShortCut` 控件自动触发

* **行为序列与强迫交互**：
  1. 受害者双击 `.chm` 文件后，Windows 调用内置可信程序微软 HTML 帮助查看器 `hh.exe` 解析内部 LZX 压缩流并自动加载 `/calc.htm`（解压体积 `101,137` 字节，主体由约 100 KB 随机小写字母噪声填充）。
  2. `/calc.htm` 首部嵌入 HTML Help ActiveX 控件（`clsid:adb880a6-d8ff-11cf-9377-00aa003b7a11`、`Command=ShortCut`），并在页面加载时通过内联 `<SCRIPT>x.Click();</SCRIPT>` 自动模拟点击以触发命令执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段可见界面提示文案（触发动作在帮助窗口加载瞬间静默完成）。

#### 阶段 3：系统工具链拉取远端脚本并自清理退出

* **行为序列与强迫交互**：
  1. `ShortCut` 控件驱动 `hh.exe` 派生 `cmd.exe` 子进程，先在公共目录临时复制脚本宿主并写入基于 `ADODB.Stream` 与 `Microsoft.XMLHTTP` 的脚本下载器，再调用隐藏窗口模式运行的 PowerShell。
  2. 后续命令从远端地址 `hxxps://projectvends[.]org/WPS/PS[.]cmd` 拉取二阶段批处理脚本并启动执行，随后清理临时落地文件并强制结束 `hh.exe` 窗口以消除前台异常驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加载 `ModiLoader` 与下游凭据窃密（基于原档案情报关联）

* **行为序列与强迫交互**：
  1. 据原始样本归档情报，远端拉取的二阶段脚本负责部署 `ModiLoader`（`DBatLoader`）并进一步投递 `FormBook`、`AgentTesla` 或 `SnakeKeylogger` 等下游凭据窃密器，收割企业财务与邮件账户凭据。
  2. 静态分析边界说明：远端载荷 `PS[.]cmd` 托管于外部服务器，未内置在本地 `77,075` 字节 `.chm` 实体中；本地样本本身不含自定义密码输入框或钓鱼表单。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ITSF 容器结构与 ActiveX `ShortCut` 触发锚点（提取自本地实样 `c9385f9b...chm`）**：
  * 文件采用 `ITSF` / `LZXC` 压缩封装（`HHA Version 4.74.8702`），解包 `/calc.htm` 可见如下脱敏触发结构及大量随机填充字符串：
```text
Container Magic : 0x49545346 ("ITSF") | Size: 77,075 bytes
Embedded Page   : /calc.htm (Uncompressed: 101,137 bytes)
ActiveX Control : <OBJECT id=x classid="clsid:adb880a6-d8ff-11cf-9377-00aa003b7a11">
                    <PARAM name="Command" value="ShortCut">
Auto Trigger    : <SCRIPT>x.Click();</SCRIPT> + ~100 KB 随机小写字符填充
Remote Payload  : hxxps://projectvends[.]org/WPS/PS[.]cmd (已去活)
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（初始访问 / 执行 / 防御规避）**：借助 LZX 压缩的 `.chm` 容器隐藏静态脚本特征，并利用可信系统组件 `hh.exe` 的 `ShortCut` 机制派生系统命令与下载工具链，同时以随机字符填充干扰熵值与启发式扫描。
  * **防御缓解措施**：网关及终端策略应阻断来自外部邮件或压缩包的 `.chm` 文件直接运行，解包检测 `/calc.htm` 等嵌入页是否调用 `adb880a6-d8ff-11cf-9377-00aa003b7a11`（`ShortCut`），并严格拦截 `hh.exe` 派生 `cmd.exe`、`powershell.exe` 或脚本解释器子进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b`）：[https://bazaar.abuse.ch/sample/c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b/](https://bazaar.abuse.ch/sample/c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b/)
  * 样本与归档校验：解包实样 SHA-256 `c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b`（`77,075` 字节）；原始加密归档 ZIP SHA-256 `3bc3a6c39f57216f2cf80b7705071ef37d88645d1a073e2b8d1d061f1bbc3023`（`69,405` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ModiLoader-CHM_c9385f9be9ce_c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ModiLoader-CHM_c9385f9be9ce63aa.chm`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c9385f9be9ce63aa\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.chm`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c9385f9be9ce63aada94ced7076bada0b3b46ac3ceef3d55f09d9330a1f07b7b.zip`
