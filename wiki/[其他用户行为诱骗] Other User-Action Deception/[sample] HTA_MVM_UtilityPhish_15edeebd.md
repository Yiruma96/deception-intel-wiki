# [sample] 仿冒匈牙利国家能源服务 `MVM` 无边框 HTA 进度窗口静默加载木马案（`15edeebd`）

* **攻击类型**：其他用户行为诱骗 · 品牌桌面应用伪装窗口与 Windows HTA 载荷投递
* **活跃时间与地区**：2026 年 1 月 13 日首发（本地核验归档于 2026 年 12 月 6 日） · 面向匈牙利地区能源服务用户（全程采用匈牙利语界面文案，仿冒匈牙利国家电力能源服务 `MVM Next`） · 明文 HTA 文件大小 `8,485` 字节（未披露实际感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族与载体**：`MVM_HTA_Phish` · 载体名 `mvmnext.onlineugyintezes.hta`（窗口标题 `MVM Központ`，HTA 应用名 `MVM`，无密码输入框）
  * **去活控制与遥测端点**：载荷请求端点 `hxxps://magyarszamla[.]online/fall_back`、错误遥测上报端点 `hxxps://magyarszamla[.]online/error`
  * **完整 SHA-256**：`15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MVM_HTA_Phish_15edeebdfb01_15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MVM_HTA_Phish_15edeebdfb017c11.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 MVM 能源客户端无边框居中桌面窗口建立信任

* **行为序列与强迫交互**：
  1. 样本以匈牙利能源门户相关域名拼写命名（`mvmnext.onlineugyintezes.hta`），诱骗用户以官方账单或客服桌面客户端的名义双击运行。
  2. `mshta.exe` 加载后自动将窗口调整为 `480×380` 像素并屏幕居中，隐藏原生窗框与标题栏，自行绘制可拖拽顶部栏、深蓝企业徽章与版权声明，渲染为类似官方“中央系统检测模块”的桌面软件窗口。
* **真实诱骗原话 / 界面文案**：

> **【高仿 MVM 官方客户端主界面文案（匈牙利语原文）】**
> * 窗口标题：`"MVM Központ"`（匈牙利语：“MVM 中心”）
> * 顶部可拖拽徽标：`"MVM Biztonsági Rendszer"`（匈牙利语：“MVM 安全系统”）
> * 官方渠道标识：`"HIVATALOS CSATORNA"`（匈牙利语：“官方渠道”）
> * 主标题与副标题：`"MVM Alkalmazás"` / `"Központi Rendszerellenőrző Modul"`（匈牙利语：“MVM 应用” / “中央系统检查模块”）
> * 页脚版权：`"© 2026 MVM Next online ügyfélszolgálat"`（匈牙利语：“© 2026 MVM Next 在线客户服务”）

#### 阶段 2：进度条安抚、主机信息回传与最多 5 次自动重试

* **行为序列与强迫交互**：
  1. 窗口打开 `1` 秒后自动触发后台流程，界面动态刷新连接计数与蓝色进度条以安抚用户等待，并不展示任何登录或密码输入框。
  2. 后台将本机计算机名与当前用户名封装为 JSON POST 至 `magyarszamla[.]online/fall_back` 请求下发二阶段配置；若发生网络异常或返回 HTTP 400 错误，则向 `/error` 上报错误遥测，并在失败时每隔 `5` 秒自动重试（最多 `5` 次）。
* **真实诱骗原话 / 界面文案**：

> **【连接与异常安抚进度条状态文案（`#statusText`）】**
> * `"Indítás..."`（匈牙利语：“正在启动...”）
> * `"Csatlakozás (1/5)..."`（匈牙利语：“正在连接 (1/5)...”）
> * `"Hiba. Újrapróbálás 5mp múlva..."`（匈牙利语：“错误。5 秒后重试...”）
> * `"Hiba 400: Kérés elutasítva. Leállítva."`（匈牙利语：“错误 400：请求被拒绝。已停止。”）
> * `"Minden próbálkozás sikertelen."`（匈牙利语：“所有尝试均已失败。”）

#### 阶段 3：二阶段载荷多通道落盘、解除安全标记与静默启动

* **行为序列与强迫交互**：
  1. 若 `/fall_back` 返回包含 `download_url` 与 `filename` 的 JSON 响应，脚本将落盘目标指向当前用户 `%APPDATA%` 目录，并依次尝试内置 HTTP 流与隐藏后台脚本双通道将远端文件下载至本地。
  2. 文件落盘后，脚本自动执行解除文件安全区标记并拉起运行二阶段程序，同步在界面提示“已成功启动”，随后延迟 `2.5` 秒自动关闭伪装窗口。
* **真实诱骗原话 / 界面文案**：

> **【下载与启动完成阶段进度文案（`#statusText`）】**
> * `"Letöltés folyamatban..."`（匈牙利语：“正在下载...”）
> * `"Letöltés (Biztonsági mód)..."`（匈牙利语：“正在下载（安全模式）...”）
> * `"Indítás..."`（匈牙利语：“正在启动...”）
> * `"Sikeresen elindítva!"`（匈牙利语：“已成功启动！”）

---

### 真实样本静态逆向与代码对抗特征

* **无边框 HTA 视觉伪装属性**：文件头部声明 `<hta:application id="MVMApp" applicationname="MVM" border="none" caption="no" showintaskbar="yes" singleinstance="yes" sysmenu="yes" windowstate="normal" scroll="no" selection="no">`，彻底隐藏浏览器/脚本宿主边框，并自实现鼠标拖拽移动与平滑渐变进度条组件（`#pFill`），不含任何密码输入控件。
* **主机侦察与双通道投递逻辑**：内嵌 `WScript.Shell`、`WScript.Network`、`Scripting.FileSystemObject` 及 `MSXML2.ServerXMLHTTP.6.0` 组件交互，实现主机名/用户名收集、远程配置拉取、故障遥测上报以及多路径下载落地与执行交接。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于本地捕获 HTA 实样全量静态分析整理，关联事件见母页 `[事件] 仿冒匈牙利国家能源MVM无边框HTA桌面应用进度条伪装静默下载执行后门案.md`）
* **真实下载样本**：
  * **完整 SHA-256**：`15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MVM_HTA_Phish_15edeebdfb01_15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MVM_HTA_Phish_15edeebdfb017c11.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15edeebdfb017c11\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip`（归档密码 `infected`）
