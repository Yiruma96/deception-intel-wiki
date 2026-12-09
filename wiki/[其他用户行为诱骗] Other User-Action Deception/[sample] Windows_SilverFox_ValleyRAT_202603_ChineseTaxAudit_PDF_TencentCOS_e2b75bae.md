# [sample] Windows_SilverFox_ValleyRAT_202603_ChineseTaxAudit_PDF_TencentCOS_e2b75bae（2026-03 银狐税务抽查名单 PDF：繁体公文伪装与腾讯云 COS 载荷直链实样）

* **攻击类型**：其他用户行为诱骗（Initial Access / Execution / Defense Evasion） · 冒充税务稽查公示 PDF 钓鱼与国内公有云对象存储（COS）载荷托管分发
* **活跃时间与地区**：2026-03-13 首次捕获（MalwareBazaar 归档，关联标注 `ValleyRAT (SilverFox)` 及标签 `9010-360sdgg-com`） · 面向中文政企与财务人员的 Windows 终端；具体波及省市、感染数量与涉案金额未披露
* **涉事软件与样本**：
  * **记录交付文件名与体积**：`Shui Wu Chou Cha She Shui Qi Ye Ming Dan .pdf`（单页 PDF 钓鱼载体，实测体积 `158,441` 字节；元数据 `Creator: Administrator`、`Producer: TS1.6`；加密归档 ZIP 体积 `139,119` 字节）
  * **恶意家族标注**：`ValleyRAT (SilverFox)`（注：PDF 本身为前端诱饵载体，下游安装包内部逻辑不在本 PDF 字节范围内，家族归属源自原档案与父级事件关联）
  * **公有云分发与关联 URL（已去活）**：页面现行交互链接指向 `hxxps://fuued5-1329400280[.]cos[.]ap-guangzhou[.]myqcloud[.]com/%E6%B6%89%E7%A8%85%E4%BC%81%E6%A5%AD%E5%90%8D%E5%96%AE[.]zip`（`涉稅企業名單.zip`）；PDF 对象结构内另留存 `00-1321729461[.]cos[.]ap-guangzhou[.]myqcloud[.]com` 与 `6-1321729461[.]cos[.]ap-guangzhou[.]myqcloud[.]com` 下的 `lnstaller[.]msi`、`24-12-13uninstall[.]exe`、`uninstall[.]exe`、`2uninstall[.]exe`、`2024[.]7z` 与 `2024年12月份税务抽查名单公示[.]7z`（另含 `hxxp://www[.]baidu[.]com` 干扰链）
  * **样本 SHA-256**：`e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc`（加密归档 ZIP SHA-256：`e93112c666ab9ad703e90cbafbe3835c228eeb34a11435e22cafae9836a430c5`）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT_(SilverFox)_e2b75baeb7ed_e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT_(SilverFox)_e2b75baeb7ed21fb.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假税务抽查公文投递与“电脑版开启”强迫指引

* **行为序列与强迫交互**：
  1. 攻击者通过即时通讯工具或邮件向企业财务发送冒充税务抽查公示的 PDF 文档 `Shui Wu Chou Cha She Shui Qi Ye Ming Dan .pdf`。
  2. 文档正文中伪造公文文号、行政条例依据与追溯核查威慑话术，同时在文末明确注解要求“用电脑版开启”，刻意将手机端预览的财务人员引导至 Windows 桌面端打开下载。
* **真实诱骗原话 / 界面文案**：

> **【PDF 钓鱼公文原话（提取自本地实样第 1 页正文）】**
> * 「國稅局 113 年度稅務稽查隨機抽查企業名單公佈」
> * 「【113】財政部第1260 號」
> * 「113年稅務稽查隨機抽查結果公示」
> * 「各企業單位請下載自我查詢」
> * 「根據《中華民國政府資訊公開條例》、《國家稅務總局關於印發<推進稅務稽查隨機抽查實施方案>的通知》（【113】財政部第1260 號）的要求，現將隨機抽查結果公示如下：」
> * 「對抽取的稽查對象 112 年至 113年的稅務義務履行及其他稅法遵從情況進行檢查，如發現重大稅務違法行為線索，可向前追溯或向後延伸，請及時通知財務稅務負責人」
> * 「配合稅務局檢查稅務專員完成相關抽查工作。（註：用電腦版開啟）」
> * 「點選下載查詢」

#### 阶段 2：公有云对象存储（COS）白域名托管分发

* **行为序列与强迫交互**：
  1. 受害者在桌面端点击 PDF 中的「點選下載查詢」超链接后，浏览器直接向腾讯云广州对象存储（`*.cos.ap-guangzhou.myqcloud[.]com`）发起下载请求，获取 `涉稅企業名單.zip`（PDF 底层对象亦留存多个同桶 `.7z`/`.exe`/`.msi` 历史变体直链）。
  2. 依托国内公有云存储官方域名的高信誉度，有效绕过基于黑名单域名过滤的边界网关。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外交互话术。

#### 阶段 3：解压伪装程序与远控落地控制

* **行为序列与强迫交互**：
  1. 受害者解压下载归档后，受诱导运行伪装为名单查询或安装/卸载组件的可执行文件（如历史链接中的 `lnstaller[.]msi`、`24-12-13uninstall[.]exe`）。
  2. 依据原档案与关联事件记录，后续载荷用于部署银狐（SilverFox / `ValleyRAT`）远控木马，实施安全软件对抗与财务/网银端侧窃密操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **PDF 公文混拼诱饵与多变体 COS 托管链接特征（提取自本地实样静态核验）**：
  * **文本与链接布局**：该 PDF 以 `TS1.6` 生成，嵌入 `2` 张公文红头/印章类位图及 `10` 条 `/URI` 注释对象（含 `1` 条当前页活跃下载链接与多条历史残留对象及 1 条 `baidu[.]com` 噪声链）；正文混拼两岸税务与政企名词（如同时引用“中華民國政府資訊公開條例”与“國家稅務總局”），面向大中华区繁体办公环境。
  * **对抗原理与防御缓解措施**：攻击者借助高频合法云厂商对象存储域名托管恶意归档，利用静态 PDF 文档承载“公文合规威慑 + 强制切换 PC 端”社会工程指令。防御侧需重点审计 PDF 内嵌外部 `.zip`/`.7z`/`.exe`/`.msi` 公有云直链，并在终端侧对从压缩包解压后首次执行的未签名可执行体或安装器实施严格来源隔离与行为拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc/](https://bazaar.abuse.ch/sample/e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc/)（来源池：`live_malwarebazaar` · 记录交付名 `Shui Wu Chou Cha She Shui Qi Ye Ming Dan .pdf`）
  * **完整 SHA-256**：`e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc`（加密归档 ZIP SHA-256：`e93112c666ab9ad703e90cbafbe3835c228eeb34a11435e22cafae9836a430c5`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT_(SilverFox)_e2b75baeb7ed_e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT_(SilverFox)_e2b75baeb7ed21fb.pdf`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e2b75baeb7ed21fb\e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.pdf`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e2b75baeb7ed21fb\e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.zip`
