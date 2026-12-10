# [事件] TeaBot（Anatsa）假PDF阅读器轮换上架Play覆盖600家银行木马

* **攻击类型**：高危权限诱导（Google Play 多阶段释放器侧载与本机设备接管 DTO 银行木马）
* **活跃时间与地区**：2020 年首次发现；本轮投放期为 2023 年 3 月至 2023 年 6 月（4 个月内轮换上架 5 款投放器，总安装量超 30,000 次；报告发布于 2023-06-26） · 核心目标为美国、英国及 DACH 地区（尤其德国，新增 3 款德国银行应用），较 2022 年 8 月新增逾 90 款目标应用（拓展至德国、西班牙、芬兰、韩国、新加坡），全球覆盖近 600 款金融应用（MTI 界面显示 593 款）
* **涉事软件与样本**：
  * **恶意家族**：Anatsa（又名 TeaBot，变体标识 `Anatsa.A`，类型 RAT / Banker）
  * **Google Play 伪装投放器（5 款）**：
    * `PDF Reader - Edit & View PDF`（`lsstudio.pdfreader.powerfultool.allinonepdf.goodpdftools`，SHA-256：`ecce34c0ba83120ccf1f8e1640cd867fbfeb490dbc8a41d1cf8c577d508819c3`）
    * `PDF Reader & Editor`（`com.proderstarler.pdfsignature`，SHA-256：`128820e1c5d62523f675042da9d1e11af3191217afe308bcc17e51ad8c2ece03`）
    * `PDF Reader & Editor`（`moh.filemanagerrespdf`，SHA-256：`7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028`）
    * `All Document Reader & Editor`（`com.mikijaki.documents.pdfreader.xlsx.csv.ppt.docs`，SHA-256：`3740e6b4d259efe6a72f503429fb67db96363935a29f7428ccab5b78fa9bee73`）
    * `All Document Reader and Viewer`（`com.muchlensoka.pdfcreator`，SHA-256：`db7df65f2699817fa3ebfb3ebef106a3801a96b9da1ba6d88e727a253ae34da6`）
  * **二阶段载荷与高危权限**：托管于 GitHub，伪装为原应用附加组件（如 `Document AI Text Recognizer: Add-On`）；核心滥用权限为 `REQUEST_INSTALL_PACKAGES`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：广告引流与多账号延迟投毒

* **行为序列与强迫交互**：
  1. 攻击者通过网络广告将受害者引流至官方 Google Play 商店页面，借官方商店信任度降低防备，诱导下载伪装为 PDF 阅读器或全能文档编辑器的投放器应用。
  2. 投放器首次上架时不含恶意行为，待过审并积累安装量后通过应用更新注入下载器逻辑；同时团伙利用不同开发者账号预置多款备用应用，在活跃投放器被举报下架后的数天至数周内迅速切换接续。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段广告及商店页具体诱骗逐字话术。

#### 阶段 2：借文档权限从 GitHub 侧载伪装附加组件

* **行为序列与强迫交互**：
  1. 由于文档阅读器/文件管理类应用本身具备申请 `REQUEST_INSTALL_PACKAGES` 权限的合理业务场景，投放器可在不引发权限异常增量的前提下规避商店审核限制。
  2. 投放器运行后请求托管在 GitHub 上的页面以获取二阶段载荷地址，随后下载并诱导受害者安装伪装为原应用扩展插件（Add-On）的 Anatsa 主体木马。
* **真实诱骗原话 / 界面文案**：

> **【二阶段载荷伪装名称（报告截图实录）】**
> * `"Document AI Text Recognizer: Add-On"`（文档 AI 文本识别器：附加组件）

#### 阶段 3：覆盖近 600 款金融应用的凭据收割

* **行为序列与强迫交互**：
  1. Anatsa 植入后针对受害者设备已安装的目标银行及金融应用（全球覆盖近 600 款，含美国、英国及 DACH 地区多家主流机构）触发界面覆盖层攻击与击键记录。
  2. 同步拦截推送通知与验证短信，窃取登录账密、银行卡详情、账户余额及支付凭据。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖层钓鱼界面的具体逐字文案。

![阶段 3 实景（报告原图）：ThreatFabric MTI 情报平台记录的 Anatsa 载荷伪装名称与 593 款目标金融应用清单](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c1318c2538_30918df2.png)

#### 阶段 4：本机设备接管（DTO）无感盗刷与抗卸载驻留

* **行为序列与强迫交互**：
  1. 攻击者依托隐藏远程访问（hRAT）、篡改输入框内容及记录全部 UI 组件的能力实施本机设备接管（DTO），直接在受害者日常设备上发起欺诈转账，以规避银行基于设备指纹的风控机制。
  2. 木马具备阻止关机（Deny Power Off）、强制跳转主屏幕（Go to Home）及反杀软逃逸机制以维持持久控制；报告证实已造成多起实际资金损失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

![阶段 4 实景（报告原图）：ThreatFabric 整理的 Anatsa 分发、ATO 窃密、DTO 远控与驻留对抗能力总览](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c1318c2538_c40e7755.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Anatsa banking Trojan hits UK, US and DACH with new campaign - ThreatFabric](https://www.threatfabric.com/blogs/anatsa-hits-uk-and-dach-with-new-campaign)
