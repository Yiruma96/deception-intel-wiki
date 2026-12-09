# [sample] RemcosRAT 大小写随机化隐身 HTA 加载样本（0770df32）

* **攻击类型**：Windows HTA（`mshta.exe`）隐身窗口投递 · 大小写随机化标签规避与零尺寸/屏幕外迁移静默加载
* **活跃时间与地区**：2026-12-05（MalwareBazaar 归档首次捕获；同日存在高度同源姐妹变体 `givingmebest.hta` / `b58a364b`） · 具体波及地区、受害数量与涉案金额未在原档案披露
* **涉事软件与样本**：样本实体文件名 `0770df32caaebb9d.hta`（491,968 字节） · 情报归属家族 `RemcosRAT` · 随机大小写 HTA 属性标签 `<Hta:APplicaTiON ShOWinTaSkbaR="NO" bORDer="None" cAptioN="no" sCrOlL="nO" iD="MThx" />` · 页面标题 `<TItlE>PsxQHs</titLE>` · 调用 `ActiveXObject("WScript.Shell")` 及约 490 KB 高熵编码段 · 未见明文 C2 URL · 样本 SHA-256：`0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170`（归档 ZIP SHA-256：`7aa2d04e9fbd959709b21b02e6db2cd4ca14ac9ae00e86e76dc873df5eef1225`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_0770df32caae_0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_0770df32caaebb9d.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：HTA 脚本文件投递触发 `mshta.exe` 宿主执行

* **行为序列与强迫交互**：
  1. 攻击者投递 `.hta`（HTML Application）文件，借助 Windows 系统关联由 `mshta.exe` 直接解释运行内嵌样式与 JScript 逻辑（原档案记录其与同日 `Cleanest.hta` 共同构成活跃 HTA 投递变体）。
  2. 静态核对说明：本地实样页面采用 `display:none` 隐藏整个文档主体，内部不包含发票、金融或业务诱导文案。
* **真实诱骗原话 / 界面文案**：原文未披露外层投递话术。

#### 阶段 2：大小写随机化标签与窗口隐身属性设置

* **行为序列与强迫交互**：
  1. 样本利用 HTML/HTA 解析器对标签名与属性名大小写不敏感的特性，将应用声明随机混淆为 `<Hta:APplicaTiON ShOWinTaSkbaR="NO" bORDer="None" cAptioN="no" sCrOlL="nO" iD="MThx" />`，规避区分大小写的静态规则匹配。
  2. 通过隐藏任务栏按钮、去除窗口边框与标题栏、禁用滚动条，并附加 `<sTyle Id="YkPoAu">html,body{display:none}</sTyle>`，在窗口创建阶段即抹除可见界面元素。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：算术恒等式零尺寸缩放与屏幕外坐标迁移

* **行为序列与强迫交互**：
  1. 首个 `<scRiPt>` 标签在 JScript 中通过算术表达式隐藏字面常量，调用 `window.resizeTo((6129-6129), (-1550+1550))` 将窗口缩至 `0×0`。
  2. 紧接着执行 `window.moveTo((-35768+3768), (-30428-1572))` 将宿主窗口迁移至屏幕可见区域之外的 `(-32000, -32000)` 坐标，实现全程静默隐身驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：十进制字符码还原脚本宿主与高熵载荷边界

* **行为序列与强迫交互**：
  1. 第二段 `<ScRipt LanGuAGe="jScRIPt">` 借助 `String["fromC"+"harCode"]` 逐组还原三位十进制编码串，用于创建 `WScript.Shell` COM 对象并读取进程环境变量，文件其余约 490 KB 空间由高熵不可读数据构成。
  2. 静态边界说明：实样内部未包含账号密码输入框、网页登录框或明文外联 URL，`RemcosRAT` 家族归属依据样本库情报标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **大小写随机化 HTA 隐身头与坐标隐藏片段（提取自本地实样 `0770df32...hta` 前段）**：
  * 以下仅保留用于静态识别的大小写随机化标签、CSS 隐藏样式与窗口定位语句（内嵌字符码载荷与高熵块已省略）：
```html
<Html id="FjAWdP">
<HEAD ID="LFrqiq">
<TItlE>PsxQHs</titLE>
<Hta:APplicaTiON ShOWinTaSkbaR="NO" bORDer="None" cAptioN="no" sCrOlL="nO" iD="MThx" />
<scRiPt id="bKEaNk" LanGuAGe="jScRIPt">
var TPdNbj = window.resizeTo((6129-6129), (-1550+1550));
var ctxZjB = window.moveTo((-35768+3768), (-30428-1572));</SCRIpT>
<sTyle Id="YkPoAu">html,body{display:none}</sTyle>
<!-- 后续包含十进制字符码编码的 WScript.Shell 实例化及约 490 KB 高熵尾部 -->
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **来源池与元数据**：`MalwareBazaar_Live_2026` · 家族 `RemcosRAT` · 归档文件名 `0770df32caaebb9d.hta` · 首次捕获 `2026-12-05`
  * **SHA-256**：`0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170`（加密归档包 SHA-256：`7aa2d04e9fbd959709b21b02e6db2cd4ca14ac9ae00e86e76dc873df5eef1225`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT_0770df32caae_0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT_0770df32caaebb9d.hta`
  * **本地历史归档路径**：[0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0770df32caaebb9d/0770df32caaebb9d943a414f45ba4eacc5b2f0ecfefbc16de3e96e03d919d170.hta)
