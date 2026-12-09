# [sample] 俄 Gamaredon（2025-12）多态碎片拼接与 HTTP 请求头筛选 VBS 加载器实样（695943de）

* **攻击类型**：APT 定向网络间谍与多态脚本投递 · Windows `WScript` 多态 VBScript 加载器、字符串碎片重构与 HTTP 请求头服务端筛选
* **活跃时间与地区**：2025 年 12 月 19 日（样本首次捕获日期） · 东欧 / 乌克兰方向（归属 Gamaredon 活动分支；MalwareBazaar 归类标签 `gamawiper-loader`）
* **涉事软件与样本**：
  * **原始交付文件名**：`loader.vbs`（纯文本 VBScript，共 `1,330` 行，体积 `26,235` 字节）
  * **恶意家族**：`Gamaredon`（关联分支标签 `gamawiper-loader`）
  * **关键系统宿主与 COM 组件**：`WScript.Shell`、`MSXML2.XMLHTTP`、`ADODB.Stream`、`Scripting.FileSystemObject`
  * **静态证据边界说明**：样本自身字节中未暴露明文 `http(s)://` C2 URL、密码弹窗或直接文件擦除代码；破坏性或二阶段窃密逻辑须经服务端校验 HTTP 请求头后动态下发并通过 `ExecuteGlobal` 内存执行
  * **VBS SHA-256**：`695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78`
  * **加密归档 SHA-256**：`36816621a12e84f7acf31ebabae8345aec89c08342fc60aa897f1f3c95c48e3`（密码 `infected`）
  * **样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-GamaWiper_695943de9ea4_695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-GamaWiper_695943de9ea405a9.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：关联公文/压缩包投递与脚本宿主触发

* **行为序列与强迫交互**：
  1. 在 Gamaredon 关联行动上下文中，攻击者通常向乌克兰政务与军方目标投递伪装为官方公文的压缩包、LNK 快捷方式或远程模板附件，诱使受害者触发脚本宿主执行一阶段 `loader.vbs`（注：`695943de` 本地 VBS 字节内部仅含脚本加载逻辑，未硬编码诱饵文档名或 LNK 文本）。
  2. 脚本启动首行即执行 `on error resume next` 启用全局错误吞噬，确保运行环境出现异常或缺失对象时不弹出任何 Windows Script Host 错误框，静默完成后续加载。
* **真实诱骗原话 / 界面文案**：本地 VBS 样本字节未包含前端诱骗文案或交互提示（无界面弹窗，依托全局异常抑制静默执行）。

#### 阶段 2：多态死代码插花与运行时字符串碎片重构

* **行为序列与强迫交互**：
  1. 脚本主体充斥大量随机生成的英文拼接变量名与函数名（如 `ownerszUU`、`latchKO5`、`consistentkuQ`、`projectsi5r`、`sanctionWA2`、`soulsqLd`），并穿插无效的 `For...Next` 循环、`Do While ... Exit Do` 死循环与 `Int((UBound(...)+1)*Rnd())` 随机数组索引操作以干扰静态特征匹配。
  2. 所有关键系统对象名、环境参数与编码标识符均被拆分为多段短字符串，在运行期逐段拼接还原，例如将 `adodb.stream` 拆为 `"adodb" + ".str" + "eam"`，将 `msxml2.xmlhttp` 拆为 `"msxml" + "2.xm" + "lhttp"`，将 `WScript.Shell` 拆为 `"WScr" + "ipt.S" + "hell"`，将 `Scripting.FileSystemObject` 拆为 `"Scrip" + "ting" + ".File" + "Syst" + "emObj" + "ect"`，将 `%computername%` 拆为 `"%compu" + "tername%"`。
* **真实诱骗原话 / 界面文案**：本阶段为纯后台脚本混淆执行，无任何用户可见文案。

#### 阶段 3：定制 HTTP 请求头筛选防沙箱通信

* **行为序列与强迫交互**：
  1. 加载器实例化 `MSXML2.XMLHTTP` 与 `ADODB.Stream` 后，显式调用 `.setRequestHeader`（如 `quitV18.setRequestHeader fordK2J, audiencexpm`、`agreedSq9.setRequestHeader immenselyUan, bearsDS7`、`limbWz1.setRequestHeader detectionf7s, kettleZ9c`）向通信请求附加动态构造的自定义 HTTP 头字段，并结合 `.RegRead(...)` 读取本地注册表项与 `%computername%` 等主机环境信息。
  2. 服务端借自定义请求头校验区分真实目标主机与外部研究爬虫/沙箱环境；未携带合法上下文的独立请求将被服务端过滤，无法获取二阶段载荷。
* **真实诱骗原话 / 界面文案**：本阶段为后台网络校验通信，无用户可见文案。

#### 阶段 4：XML 编码解码与 `ExecuteGlobal` 动态内存执行

* **行为序列与强迫交互**：
  1. 脚本读取注册表与拼接数据片段后，借助 `CreateObject` 创建 XML DOM 元素节点（`soulsqLd`），设置 `.datatype` 并将拼接文本写入 `.text`，再通过读取 `.nodetypedvalue` 完成编码数据解码。
  2. 最终调用自定义转换函数还原载荷代码至变量 `latchKO5`，通过 `ExecuteGlobal(latchKO5)` 在当前脚本全局作用域动态执行服务端下发或还原出的二阶段任务（注：在已落盘的 26.2 KB `loader.vbs` 静态字节中，仅包含上述通用多态下载/解码/执行骨架，具体的二阶段载荷内容与破坏性擦除行为取决于服务端动态下发结果）。
* **真实诱骗原话 / 界面文案**：本阶段全程后台无界面静默执行，无用户可见文案。

---

### 真实样本静态逆向与代码对抗特征

* **关键字符串拆分模式（摘自本地 `695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs`）**：
  * 首行容错与碎片拼接重构 COM ProgID 及系统常量，规避对 `ADODB.Stream`、`MSXML2.XMLHTTP`、`WScript.Shell` 等敏感字符串的直接明文扫描：
```vbscript
on error resume next
consistentkuQ = consistentkuQ + "adodb"
consistentkuQ = consistentkuQ + ".str"
consistentkuQ = consistentkuQ + "eam"
projectsi5r = projectsi5r + "msxml"
projectsi5r = projectsi5r + "2.xm"
projectsi5r = projectsi5r + "lhttp"
skirtu4M = skirtu4M + "WScr"
skirtu4M = skirtu4M + "ipt.S"
skirtu4M = skirtu4M + "hell"
```
* **随机死代码插花与环境读取**：
  * 穿插 `Randomize`、`Int((UBound(...)+1)*Rnd())` 与无条件退出循环干扰控制流图：
```vbscript
Do While loseUBd = 52
    If loseUBd > 36 Then
        Exit Do
    End If
    loseUBd = loseUBd + 9
Loop
```
* **HTTP 请求头筛选、注册表读取与 XML 解码执行**：
  * 结合 `RegRead` 读取注册表数据、`.setRequestHeader` 附加筛选请求头、利用 XML 节点 `.nodetypedvalue` 解码并经 `ExecuteGlobal` 动态加载执行：
```vbscript
quitV18.setRequestHeader fordK2J, audiencexpm
prepareCbv = differscdK.RegRead(FranceAfM)
soulsqLd.datatype = bustX0D
soulsqLd.text = clenchedncS
balloonshLC = soulsqLd.nodetypedvalue
latchKO5 = pairlWZ(balloonshLC)
ExecuteGlobal(latchKO5)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本归档未附独立网页分析报告 URL（关联宏观战役上下文参见 [[[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军]]）。
* **真实下载样本**：
  * 样本来源：`MalwareBazaar` 在野归档（2025-12-19 捕获，原始文件名 `loader.vbs`）
  * VBS SHA-256：`695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78`
  * 归档 ZIP SHA-256：`36816621a12e84f7acf31ebabae8345aec89c08342fc60aa897f1f3c95c48e3`
  * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Gamaredon-GamaWiper_695943de9ea4_695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.zip`
  * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Gamaredon-GamaWiper_695943de9ea405a9.vbs`
  * 本地解包实体：[695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/695943de9ea405a9/695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs)
