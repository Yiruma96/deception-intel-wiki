# [sample] Web 2026-01 假冒 Facebook 账号恢复支持中心 PDF 钓鱼实样（/URI -> maneger-accouintr-solutieonst[.]site）

* **攻击类型**：Web 凭据钓鱼（Credential Phishing）· 纯静态 PDF 附件内嵌 `/URI` 链接中转绕过邮件网关 + 拼写扰动仿冒域名诱导账号解锁验证
* **活跃时间与地区**：首次捕获于 2026-01-09（来源池 `live_malwarebazaar`）；PDF 诱饵正文采用匈牙利语（面向匈牙利语区 Facebook/Meta 账号持有人及广告管理用户）；单样本文件大小 `134,589` 字节
* **涉事软件与样本**：
  * **原始交付文件名**：`Facebook Account Recovery Support Center 2026.pdf`
  * **恶意家族**：`Facebook-AccountRecovery-PDF-Phish`
  * **伪装品牌**：Facebook / Meta（页面底部标注 `Meta © 2025`）
  * **文档制作元数据**：`Creator: Canva` / `Producer: Canva`
  * **PDF 内嵌 `/URI` 钓鱼地址**：`hxxps://www[.]maneger-accouintr-solutieonst[.]site/step1`（扭曲拼写仿冒 `manager-account-solutions`）
  * **关联父级事件**：`[事件] FaceStealer修图健身应用强制内置假Facebook登录框窃密集群`
  * **SHA-256**：`b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Facebook-AccountRecovery-PDF-Phi_b046d04b61f3_b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Facebook-AccountRecovery-PDF-Phi_b046d04b61f3ebfd.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：账号临时禁用通知 PDF 附件投递与诱导阅读

* **行为序列与强迫交互**：
  1. 攻击者使用在线设计工具 Canva 制作不含任何宏或 JavaScript 脚本的纯静态单页 PDF 文件 `Facebook Account Recovery Support Center 2026.pdf`，借附件形式投递以穿透邮件网关对正文钓鱼链接的拦截。
  2. 受害者打开 PDF 后，页面呈现出高度仿冒 Meta 官方风格的移动端安全提示界面：顶部展示 `facebook` 标志与紫色链条加锁保险箱插图，正文声称账号已被临时禁用并触发更严格的安全验证要求，以三项带图标的步骤说明引导受害者点击蓝色大号按钮启动解锁流程。
* **真实诱骗原话 / 界面文案**：

> **【PDF 画面匈牙利语诱骗原话（经本地 PDF 实样 OCR 提取）】**
> * 品牌与版权标识：`"facebook"` / `"Meta © 2025"`
> * 主标题：`"Védd meg fiókodat ellenőrzéssel!"`（通过验证保护你的账号！）
> * 停封告警正文：`"Fiókját ideiglenesen letiltottuk. Ezért szigorúbb biztonsági követelmények vonatkoznak rá. Létrehoztuk ezt a biztonsági programot, hogy segítsünk feloldani fiókját."`（您的账号已被暂时停用。因此适用更严格的安全要求。我们创建了此安全程序以帮助解锁您的账号。）
> * 验证引导要点 1：`"Aktiváltunk egy speciális védelmet a fiókod feloldásához."`（我们已启用一项特殊保护以解锁您的账号。）
> * 验证引导要点 2：`"Az alábbiakban végigvezetjük Önt a teljes folyamaton, és segítünk befejezni az aktiválást a webhely feloldásához."`（下文将引导您完成整个流程，并帮助您完成激活以解锁网站。）
> * 验证引导要点 3：`"Bizonyos biztonsági lépéseket kell tenni az ellenőrzéshez."`（需要完成特定安全步骤以进行验证。）
> * 行动按钮文案：`"Ellenőrzés indítása"`（开始验证）

![阶段 1 实景（本机实拍，SHA-256 前缀 b046d04b61f3）：打开 PDF 后呈现高仿 Facebook 匈牙利语账号安全验证页，包含 facebook 品牌标识、紫色链条锁定保险箱插图、"Védd meg fiókodat ellenőrzéssel!" 标题、三项安全验证要点、蓝色 "Ellenőrzés indítása" 按钮及底部 "Meta © 2025" 字样](../../assets/samples/web/b046d04b61f3_offline_browser.png)

#### 阶段 2：点击按钮触发 `/URI` 跳往拼写扰动仿冒域名

* **行为序列与强迫交互**：
  1. 受害者点击 PDF 中的 `"Ellenőrzés indítása"` 按钮热区后，PDF 内嵌的 `/URI` 动作将浏览器重定向至外部拼写扰动（Typosquatting）钓鱼域 `hxxps://www[.]maneger-accouintr-solutieonst[.]site/step1`。
  2. 攻击者刻意将正规词根 `manager-account-solutions` 拆拼为 `maneger-accouintr-solutieonst` 并注册廉价 `.site` 顶级域，以规避基于品牌关键词和字符相似度的域名告警。
* **真实诱骗原话 / 界面文案**：本阶段依赖 PDF 内部 `/URI` 超链接自动跳转，路径 `/step1` 暗示多阶段账号恢复流程的起点。

#### 阶段 3：外部多步登录着陆页凭据与 2FA 收割（基于外链边界与同序列参照）

* **行为序列与强迫交互**：
  1. 需明确说明：本地捕获的 PDF 本体不含密码输入控件（`has_pwd_input=false`），实际的账号密码及二次验证码（2FA）采集发生在 `/URI` 指向的外部着陆页 `maneger-accouintr-solutieonst[.]site/step1`（远端网页内容未落盘，仅作外链行为边界记录）。
  2. 在该类跳转后的外部钓鱼站点中，通常会呈现仿冒账号登录或口令核验表单，诱导受害者输入 Facebook 账号密码、短信/动态验证码及广告账户绑卡信息。
* **真实诱骗原话 / 界面文案**：远端着陆页原话未包含在本地 PDF 样本内；同序列外部口令收集表单常见界面文案如 `"Enter password"`（输入密码）与 `"This is a secured Document. Login to Access Document!"`（见同序列参照截图）。

![阶段 3 实景（同序列真实样本参照，用于说明点击外链后着陆页常见的凭据收集形态）：通用高仿凭据验证页呈现邮箱回显、"Enter password" 提示、密码输入框及确认按钮](../../assets/samples/web/8f04100e8545_offline_browser.png)

---

### 真实样本静态逆向与代码对抗特征

* **纯静态无脚本 PDF 链接走私**：经字节级与 PDF 对象扫描确认，该 134,589 字节 PDF 由 `Canva` 导出生成（`/Creator (Canva)`、`/Producer (Canva)`），文件内无任何 JavaScript 或宏代码，仅通过标准 PDF 注解 `/URI` 动作指向外部钓鱼站，从而完全绕过针对文档脚本与恶意宏的查杀规则：

```text
/Producer (Canva)
/Creator  (Canva)
/URI (https://www.maneger-accouintr-solutieonst.site/step1)
```

* **多处字母错拼与多步路径设计**：目标域名 `maneger-accouintr-solutieonst[.]site` 在 `manager`、`account`、`solutions` 三个词根中同时引入插字与元音替换扰动（`maneger` / `accouintr` / `solutieonst`），并搭配 `/step1` 路径引导多步表单收割。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于本地在野捕获实样字节级逆向的独立样本分析档案，样本来源池为 `live_malwarebazaar`）
* **真实下载样本**：
  * `MalwareBazaar` 捕获实样（`live_malwarebazaar`，`2026-01-09`）｜完整 SHA-256：`b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Facebook-AccountRecovery-PDF-Phi_b046d04b61f3_b046d04b61f3ebfd9410c8b4f365118e29470fb6c54529c2425f553eb6364d8e.zip`
  * 本地解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Facebook-AccountRecovery-PDF-Phi_b046d04b61f3ebfd.pdf`
