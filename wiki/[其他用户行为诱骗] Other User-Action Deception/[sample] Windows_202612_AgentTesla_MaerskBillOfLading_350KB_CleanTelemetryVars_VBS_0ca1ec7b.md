# [sample] Windows_202612_AgentTesla_MaerskBillOfLading_350KB_CleanTelemetryVars_VBS_0ca1ec7b（2026-12 马士基海运提单主题 Maersk BL-37289758.vbs：350 KB 伪企业报表变量与尾部注释填充实样）

* **攻击类型**：其他用户行为诱骗（海运提单主题脚本投递与语义变量稀释混淆 · Execution / Defense Evasion） · 通过国际海运提单编号命名 `.vbs` 脚本诱导双击触发，全篇铺设仿商业报表常量与尾部伪随机注释稀释代码密度，并在静默逻辑中动态重构对象与解码内嵌载荷
* **活跃时间与地区**：2026-12-04 首次捕获（MalwareBazaar 归档） · 面向国际海运货代与外贸单证主题场景（无特定国别定位）；具体受害规模、感染量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `Maersk BL-37289758-HLCUSEL2609BDGY5-PDF.vbs`（Windows VBScript 明文脚本，实测体积 `349,800` 字节，共 `2,273` 行，无数字签名；原旧档案正文亦曾简记为 `Maersk BL-37289758-HLCUSEL2609BD.vbs`）
  * **恶意家族与归类**：情报归档标签 `AgentTesla`（`AgentTesla-MaerskBL-VBS`）；本地可见字节仅呈现投递与解码骨架，不含浏览器/邮箱窃密代码及密码框 UI
  * **网络与结构边界**：可见字节中无明文 URL、域名或 C2 地址；中部含多段字符串拼接与异或解码例程，尾部由大段 `'fc...` 注释与伪遥测标记填充
  * **SHA-256**：`0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4`（加密归档 ZIP SHA-256：`f12d8b7f4db03b09d8f1632dc1e9f6ecad8422c461a1bc59e1d03f7bed2eaf14`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-MaerskBL-VBS_0ca1ec7b5185_0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-MaerskBL-VBS_0ca1ec7b51855dd9.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：海运提单命名伪装与诱骗双击触发

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归档与原档案记录，攻击者将 VBScript 脚本命名为仿马士基/赫伯罗特海运提单编号格式（`Maersk BL-...-PDF.vbs`），针对外贸单证及物流岗位人员投递，利用末尾 `-PDF` 视觉误导诱导双击打开。
  2. 本地脚本自身纯为后台执行体，不包含邮件正文、网页表单或假密码弹窗等交互界面。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文与对话诱骗话术，诱骗要素仅体现于情报归档记录的原始交付文件名。

> **【伪装投递文件名（情报归档元数据）】**
> * `"Maersk BL-37289758-HLCUSEL2609BDGY5-PDF.vbs"`（英语/海运提单编号格式：“马士基海运提单 BL-37289758-HLCUSEL2609BDGY5 PDF 文档 .vbs”）

#### 阶段 2：WSH 接管执行与伪企业报表变量稀释掩护

* **行为序列与强迫交互**：
  1. 受害者双击 `.vbs` 文件后，系统由 Windows Script Host（`wscript.exe`）接管执行流，率先经过头部大量仿商业报表与遥测系统命名的死变量、常量与无副作用算术过程。
  2. 随后脚本进入条件分支，将分散存储的多段编码字符串拼接并送入自定义解码例程，在运行期还原隐藏字符串并动态创建宿主 COM 对象，同时借助文件尾部逾千行 `'fc...` 填充注释稀释可疑代码密度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内嵌隐藏载荷展开与静态边界说明

* **行为序列与强迫交互**：
  1. 根据原档案归档情报，该加载器在运行期完成载荷解码后用于投放 `AgentTesla` 信息窃密木马，以窃取受害终端的邮箱与浏览器凭据。
  2. 静态分析边界说明：经核验本地 `349,800` 字节明文文本，除中部编码数据与解码骨架外，可见区域未暴露明文 C2 URL、Maersk 文本串或 `AgentTesla` 窃密模块本身，完整下游外联与窃密行为需待隔离环境运行期解包后方可实证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪企业报表变量与尾部注释填充特征（核验自本地实样 `0ca1ec7b...vbs`）**：
  * 头部采用规范的商业报表风格标识符声明死常量，尾部则填充大量伪随机注释行并夹杂 `' section committed`、`' digest computed`、`' page synced` 等工程状态伪注释（仅展示非功能性声明与注释锚点）：
```vbscript
Dim FinalReport1349 : FinalReport1349 = "emea-4291"
Const DefaultPreview8340 = 31
Const FlatNode1206 = 50221
' ... 尾部大量 "'fc..." 填充注释与 "' section committed ..." / "' page synced ..." 伪标记
```
* **架构原理与防御缓解措施**：
  * **架构原理（Execution / Defense Evasion）**：通过“仿企业业务命名变量 + 无害算术子过程 + 尾部大体积注释填充”降低脚本整体混淆熵值并干扰头尾片段采样检测，同时利用分段字符串拼接与按位异或解码隐藏 COM 对象及下游载荷。
  * **防御缓解措施**：在邮件网关与终端拦截含 `-PDF.vbs` 等伪文档双特征命名的脚本附件；静态扫描需剔除未引用声明与注释块并重点识别动态解码传入 `CreateObject` 的调用模式；终端策略限制非签名 `.vbs` 关联 `wscript.exe` 执行及派生脚本宿主子进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原有样本档案及本地实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4/](https://bazaar.abuse.ch/sample/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4/)
  * **SHA-256**：`0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4`（加密归档 ZIP SHA-256：`f12d8b7f4db03b09d8f1632dc1e9f6ecad8422c461a1bc59e1d03f7bed2eaf14`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-MaerskBL-VBS_0ca1ec7b5185_0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-MaerskBL-VBS_0ca1ec7b51855dd9.vbs`
  * **关联本地历史归档路径**：[0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0ca1ec7b51855dd9/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.vbs)；[0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0ca1ec7b51855dd9de7e5f7371993a32657c773f836b582eb85c9b2bb88f73a4.zip)
