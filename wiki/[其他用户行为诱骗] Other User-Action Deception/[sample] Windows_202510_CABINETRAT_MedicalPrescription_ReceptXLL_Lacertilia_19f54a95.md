# [sample] Windows 2025-10 CABINETRAT 伪造乌语医疗处方 Excel XLL 加载项 recept_ruslana_nekitenko.xll（lacertilia 差异化构建、Resiliency 禁用项清除与 PNG 隐写实样 · 19f54a95）

* **攻击类型**：其他用户行为诱骗 · 恶意 Excel `.xll` 原生加载项定向鱼叉投递、Office 禁用项清理与伪造签名结构规避（Initial Access / Execution / Defense Evasion） · 利用高情感紧迫度的个人姓名乌克兰语医疗处方文件名 `recept_ruslana_nekitenko.xll`（乌语意为“鲁斯兰·内基坚科的医疗处方”），诱导目标在 Excel 加载项安全告警中点击启用原生 DLL，随后在后台执行反虚拟机检测、清理 Office 禁用黑名单并从内嵌 PNG 隐写载体解密载荷
* **活跃时间与地区**：2025-10-01（MalwareBazaar 归档捕获日期；主 `.xll`、`runner_exe` 与 `loader_xll` PE 编译时间戳分别为 `2025-09-15 14:00:15 UTC` 与 `2025-09-15 14:00:13 UTC`，早于同家族 `dodatok.xll` 构建一周；内嵌 `spreadsheet_xlsx` 文档修改时间为 `2025-07-25T18:43:49Z`） · 面向乌克兰语个体目标；原档案未披露具体感染数量与涉案金额
* **涉事软件与样本**：
  * **恶意载体与内嵌组件**：`recept_ruslana_nekitenko.xll`（x64 MinGW-w64 `GCC 12` 编译原生 Excel `.xll` DLL，实测 `289,280` 字节，外层无签名，导出入口 `xlAutoOpen` 等 `164` 个未剥离符号；`.text` 节含 `lacertilia` 等随机英文词典填充串）；`.data` 节内嵌四组二进制对象：
    1. `spreadsheet_xlsx`（偏移 `0x0bd80`，`12,081` 字节，SHA-256 `fe07542413e38358eecae83b490d2dfa9c899bfb89c56b7cf6a350f916bb7cba`，LibreOffice Linux 生成的 `ru-RU` 占位 `.xlsx` 工作簿）
    2. `runner_exe`（偏移 `0x0ecc0`，`63,272` 字节，SHA-256 `cc9a50e2e6a6456c9f8b86f3ba4451cd7306c57ca9c4377ca0e29b357e1b1dd5`，尾部偏移 `41,984` 处拼接 `21,288` 字节微软 `WIN_CERTIFICATE` 块，含 `Microsoft Windows Code Signing PCA 2024` 与 `Microsoft Root Certificate Authority 2010` 链条信息）
    3. `Office_png`（偏移 `0x1e400`，`121,493` 字节，SHA-256 `bac9e042b9e4433c5d3a50f23be990ae59b326c162ac7ad81cdc1fce11f98fe0`，`2000×1333` PNG 结束标志 `IEND`+CRC 后附加 `85,072` 字节加密尾部数据）
    4. `loader_xll`（偏移 `0x3bea0`，`27,648` 字节，SHA-256 `b81b3bc94f8849f951f1c5883c271aa639bb12ff6e09a9b5f63b2c9140469877`，含 `xlAutoOpen` 与 `checkDebuggerFromPEB` 的二阶段 XLL 加载器）
  * **恶意家族**：`CABINETRAT` / `CABINETRAT-Medical-XLL`
  * **持久化与反沙箱特征**：`schtasks /create /sc hourly /mo 12 /tn "%s" /tr "%s" /f /RL LIMITED /IT`、`Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems`、`SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\EXCEL.EXE`、`XLSTART` 自启目录及反虚拟机特征字 `VMware`、`VirtualBox`、`VBox`、`Xen`、`QEMU`、`Parallels`、`Hyper-V`、`Microsoft Basic Display`
  * **SHA-256**：`19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641`（原始加密归档 ZIP SHA-256：`1f3591ba3f9b04a0f3813a1d93614f4c2104260f9793bf3fb5f29815be1a8219`，`145,610` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CABINETRAT-Medical-XLL_19f54a957371_19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CABINETRAT-Medical-XLL_19f54a95737182ba.xll`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以具体个人姓名的乌克兰语医疗处方文件投递 `.xll` 诱饵

* **行为序列与强迫交互**：
  1. 攻击者面向特定目标构造具有高度个人关联性与民生紧迫感的医疗单据命名附件 `recept_ruslana_nekitenko.xll`，利用 Excel 原生 DLL 加载项（`.xll`）绕过微软对互联网来源文档 VBA 宏的默认封锁。
  2. 目标双击打开附件时，Excel 触发原生加载项安全提示对话框；受害者出于查看个人医疗处方的急切心理手动点击启用，直接调用导出函数 `xlAutoOpen` 启动恶意执行链。
* **真实诱骗原话 / 界面文案**：

> **【外部投递诱饵文件名（原档案记录）】**
> * `"recept_ruslana_nekitenko.xll"`（乌克兰语转写，意为“鲁斯兰·内基坚科的医疗处方”）

#### 阶段 2：释放内嵌 `.xlsx` 占位工作簿并清理原始 `.xll` 痕迹

* **行为序列与强迫交互**：
  1. 加载项在入口阶段提供 `SpawnXlsx`、`replaceXLLtoXLSX` 与 `deleteme` 等导出接口，用于从 `.data` 节释放并打开内嵌工作簿 `spreadsheet_xlsx`（`12,081` 字节），同时尝试消除原始 `.xll` 残留以掩盖真实载荷来源。
  2. 对本地实样 `spreadsheet_xlsx` 的静态解包显示，该工作簿由 `LibreOffice/24.8.7.2$Linux_X86_64` 生成（`dc:language=ru-RU`），`xl/sharedStrings.xml` 共 `7` 条词条，实际填充了一篇与医疗处方主题无关的俄语政治讽刺文本（呈 CP1251-UTF-8 双重编码乱码形态），表明此构建版本的内嵌 `.xlsx` 仅作占位掩护文档，主要社工诱骗由投递文件名承担。
* **真实诱骗原话 / 界面文案**：

> **【内嵌占位工作簿元数据（提取自本地实样 `docProps/core.xml` 与 `app.xml`）】**
> * `"LibreOffice/24.8.7.2$Linux_X86_64"` / 语言标记：`"ru-RU"`

#### 阶段 3：反虚拟机探测、清除 Excel `DisabledItems` 并利用伪签名块辅助执行

* **行为序列与强迫交互**：
  1. 样本导出接口与数据节包含完整环境侦测组件（`enum_disp_dev`、`getsystemfirmwaretable`、`global_mem_status`、`wine_func`），匹配 `VMware`、`VirtualBox`、`VBox`、`Xen`、`QEMU`、`Parallels`、`Hyper-V` 及 `Microsoft Basic Display` 等虚拟化特征以规避沙箱分析。
  2. 随后释放 `runner_exe`（`63,272` 字节）定位 `SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\EXCEL.EXE`，枚举并清理 `Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems` 黑名单条目，避免加载项因异常崩溃被 Excel 永久禁用；同时该 MinGW 二进制尾部偏移 `41,984` 处拼接了 `21,288` 字节微软 `WIN_CERTIFICATE` 块（引用 `Microsoft Windows Code Signing PCA 2024`），干扰仅基于证书字符串匹配的静态查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：建立定时任务与 `XLSTART` 持久化并解码 `Office_png` 隐写载荷

* **行为序列与强迫交互**：
  1. 主体借助 `WriteAutorunReg`、`RunOnce`、`XLSTART` 启动目录部署及 `schtasks /create /sc hourly /mo 12 /tn "%s" /tr "%s" /f /RL LIMITED /IT` 创建每 12 小时周期性计划任务，并联动二阶段加载器 `loader_xll`（含 `checkDebuggerFromPEB` 反调试与独立字符串解码例程）。
  2. 结合 `Office_png`（`2000×1333` PNG 正常图像 `IEND`+CRC 后附加 `85,072` 字节加密数据）与 `decode_str_pic` / `decode_array_str_pic` 导出符号，样本从图片尾部解码二阶段 `CABINETRAT` 远控载荷（注：加密载荷及最终 C2 端点位于静态解密与动态执行边界外，未在本轮离线分析中运行还原）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PE 结构、差异化构建标记与内嵌载荷锚点（提取自本地实样 `19f54a95...xll`，纯静态结构元数据）**：

```text
PE Header         : x86-64 DLL (MinGW-w64 GCC 12 20220819) | 289,280 bytes | Compiled: 2025-09-15 14:00:15 UTC
Outer SecurityDir : offset=0, size=0 (outer .xll is unsigned)
Build Noise (.text): "lacertilia" (at 0x4723, among dictionary padding strings for per-build hash variation)
Key Exports (164) : xlAutoOpen, SpawnXlsx, replaceXLLtoXLSX, DropFile, Runner, RunOnce,
                    CreateHourlyTask, WriteAutorunReg, deleteme, decode_str_pic, decode_array_str_pic
Embedded Blobs    :
  ├─ spreadsheet_xlsx (off 0x0bd80,  12,081 B, ZIP)  -> LibreOffice ru-RU placeholder workbook
  ├─ runner_exe       (off 0x0ecc0,  63,272 B, PE64) -> Appended WIN_CERTIFICATE (off 41984, 21288 B):
  │                                                     Microsoft Windows Code Signing PCA 2024 / Root 2010
  ├─ Office_png       (off 0x1e400, 121,493 B, PNG)  -> 2000x1333 image + 85,072 B trailing payload after IEND
  └─ loader_xll       (off 0x3bea0,  27,648 B, PE64) -> Secondary XLL (checkDebuggerFromPEB, shellcodeFile*)
Registry & Task   : SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\EXCEL.EXE
                    Software\Microsoft\Office\%s\Excel\Resiliency\DisabledItems
                    schtasks /create /sc hourly /mo 12 /tn "%s" /tr "%s" /f /RL LIMITED /IT
Anti-VM Strings   : VMware | VirtualBox | VBox | Xen | QEMU | Parallels | Hyper-V | Microsoft Basic Display
```

* **对抗原理与防御缓解**：
  * **对抗原理**：通过“民生/个人医疗命名鱼叉 + 非对称静态载荷布局（词典串 `lacertilia` 扰动文件哈希 + 伪造微软证书块掩护 `runner_exe` + PNG `IEND` 尾部加密隐藏载荷）”同时绕过邮件宏禁令、哈希黑名单与轻量证书字符串规则。
  * **防御缓解**：通过策略禁止加载非可信路径及邮件附件携带的 `.xll` 原生插件；对 PE 证书实施完整 Authenticode 密码学摘要与签名校验而非仅校验颁发者字串；监控异常进程修改 `Excel\Resiliency\DisabledItems`、向 `XLSTART` 写入文件及创建高频 `schtasks` 任务的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641/](https://bazaar.abuse.ch/sample/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641/)（来源池：`live_malwarebazaar`；原始样本名 `recept_ruslana_nekitenko.xll`；捕获日期 `2025-10-01`；家族标签：`CABINETRAT`）
  * **SHA-256**：`19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641`（原始加密归档 ZIP SHA-256：`1f3591ba3f9b04a0f3813a1d93614f4c2104260f9793bf3fb5f29815be1a8219`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CABINETRAT-Medical-XLL_19f54a957371_19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CABINETRAT-Medical-XLL_19f54a95737182ba.xll`
  * **关联本地历史归档路径**：[19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.xll](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/19f54a95737182ba/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.xll)；[19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%8B%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/19f54a95737182ba63b189f56ac9df046984efbaebb9ffc8bab63246f83b7641.zip)
