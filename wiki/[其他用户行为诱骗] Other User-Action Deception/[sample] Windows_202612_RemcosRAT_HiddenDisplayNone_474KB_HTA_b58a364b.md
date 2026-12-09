# [sample] Windows_202612_RemcosRAT_HiddenDisplayNone_474KB_HTA_b58a364b（2026-12-03 全隐身 474 KB 混淆 HTA：display:none、窗口样式隐藏与多态编码加载实样）

* **攻击类型**：其他用户行为诱骗 · Windows HTA（`mshta.exe`）零界面隐身执行与随机大小写标签编码加载（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档，标签 `hta, RAT, RemcosRAT`；原档案记录同期另见自动变异孪生样本 `Prodata.hta`） · 面向 Windows 桌面终端；具体受害地区、感染规模与涉案金额未披露
* **涉事软件与样本**：
  * **原始交付文件名与体积**：`givingmebest.hta`（Windows HTA 混合文件，体积 `474,909` 字节，约 `474.9 KB`）
  * **恶意家族标注**：`RemcosRAT` / `RemcosRAT-Stealth-HTA`（注：家族归属源自原档案与 MalwareBazaar 标签；静态边界内尾部加密数据段未解包）
  * **核心静态结构与对抗标识**：随机 6 位页面标题 `LkmNdp`、随机节点 ID（`xBccJa`、`iEArTC`、`pJjK`、`dbOpRP`、`hroiKh`）、大小写随机化 `<hta:APPliCAtiOn>` 标签（禁用边框、标题栏、滚动条及任务栏显示）、CSS 隐藏样式 `html,body{display:none}`、两段十进制字符码编码 JScript 及 `</html>` 尾部 `EXit /b` 后的约 `452 KB` 高熵加密载荷段；不含账号密码输入控件
  * **样本 SHA-256**：`b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770`（加密归档 ZIP SHA-256：`9068bb4f901bc25eb841975b7c7124a917cbb50031deae12dd6f07fdaf214447`，体积 `447,219` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-Stealth-HTA_b58a364ba974_b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-Stealth-HTA_b58a364ba9749760.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：HTA 载体投递与无界面窗口声明

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者通过钓鱼附件或远程脚本指令触发 `givingmebest.hta`，交由 Windows 系统宿主 `mshta.exe` 解释执行。
  2. 文件头部利用 HTML/HTA 对标签与属性名大小写不敏感的特性随机混淆声明，同时通过 `boRdEr="none"`、`CapTION="nO"`、`scroLL="no"`、`shOwiNTaSkbAr="No"` 与 `html,body{display:none}` 将全部界面元素彻底隐藏，页面内无任何业务诱饵文案或表单控件。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"givingmebest.hta"`

#### 阶段 2：首段脚本双重窗口隐身与系统样式擦除

* **行为序列与强迫交互**：
  1. 首段 `<scrIPt langUAgE="jSCRIPt">` 使用 `String["fromC"+"harCode"]` 拼接方式规避关键字特征，存放 `4,785` 位十进制三位字符码序列并在运行期解码。
  2. 解码后的脚本首先利用算术恒等式将窗口移动至屏幕外坐标 `(-32000, -32000)` 并缩为 `0×0` 尺寸，随后通过环境变量传参拉起 PowerShell 调用 `user32.dll` 接口查找对应窗口句柄、修改扩展窗口样式并隐藏窗口，确保任务栏与桌面零痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`onLOad` 触发器自定位与尾部加密载荷释放

* **行为序列与强迫交互**：
  1. 文档加载完成后触发 `<bodY onLOad="fRkMyOFq()">`，解码第二段 `17,337` 位字符码脚本；静态分析可见其包含本地或 HTTP/HTTPS 来源判断及后续加载逻辑。
  2. 文档闭合标签 `</html>` 与 `EXit /b` 之后附带约 `452 KB` 不可打印加密载荷段，脚本运行期从自身提取并解密载荷；依据 MalwareBazaar 情报归属，用于部署 `RemcosRAT` 远控木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **随机大小写隐身 HTA 头与混合文件结构（提取自本地实样 `b58a364b...hta` 前段，非可执行摘要）**：
  * 以下仅保留用于静态检测的标签结构与样式特征（两位长串字符码载荷与尾部加密数据已省略）：

```html
<HTML Id="xBccJa">
<HEaD ID="iEArTC">
<tItLe>LkmNdp</tiTLe>
<hta:APPliCAtiOn boRdEr="none" CapTION="nO" scroLL="no" shOwiNTaSkbAr="No" ID="pJjK" />
<sTyle ID="dbOpRP">html,body{display:none}</sTyle>
<scrIPt langUAgE="jSCRIPt">
var FJKvzivg=String["fromC"+"harCode"]; /* 4,785 位十进制字符码 -> 窗口离屏定位与样式隐藏 */
</sCriPT>
<SCriPt ID="hroiKh" langUAgE="jSCRIPt">
function fRkMyOFq() { /* 17,337 位十进制字符码 -> 环境加载与尾部加密段读取 */ }
</sCrIpT></HeaD><bodY onLOad="fRkMyOFq()"></bodY></Html>
EXit /b
<!-- 后续紧接约 452 KB 不可读高熵加密载荷 -->
```

* **静态对抗机制与防御要点**：
  * **对抗原理（Defense Evasion / Execution）**：通过自动化生成器随机替换标题、ID 与标签大小写绕过固定字符串规则，并结合 CSS `display:none`、零尺寸离屏坐标与系统窗口 API 实现无感知静默驻留。
  * **防御缓解措施**：解析 `.hta` 样本前应先进行标签与属性名小写归一化及 `String["fromC"+"harCode"]` 字符码还原，对同时配置 `showintaskbar="no"`、`display:none` 及尾部附带大体积非文本数据的 `.hta` 直接告警；在端侧拦截 `mshta.exe` 派生 PowerShell 或调用系统窗口隐藏 API。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770/](https://bazaar.abuse.ch/sample/b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770/)
  * **完整 SHA-256**：`b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770`（`474,909` 字节；加密归档 ZIP SHA-256：`9068bb4f901bc25eb841975b7c7124a917cbb50031deae12dd6f07fdaf214447`，体积 `447,219` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-Stealth-HTA_b58a364ba974_b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-Stealth-HTA_b58a364ba9749760.hta`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b58a364ba9749760\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b58a364ba9749760\b58a364ba97497600fb16a5616981fca01c365041c9ccbe08402df0ce3260770.zip`
