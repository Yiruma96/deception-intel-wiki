# [事件] SpyLoan高利贷勒索安卓应用群组下载逾两千万索取通讯录相册敲诈

* **攻击类型**：高危隐私权限诱导与掠夺性高利贷敲诈勒索（伪装正规快贷 App 强索通讯录、短信、通话记录与相册信息，并借高额隐形利息与隐私威胁逼债）
* **活跃时间与地区**：2020 年起出现，2022 年起经历多轮下架（ESET 2022 年初上报 20 余款超 900 万下载；Lookout 2022-11 披露 251 款 Android 与 35 款 iOS 应用，Google Play 累计超 1,500 万下载），2023 年以来持续激增——ESET 于 2023 年 12 月 5 日披露 18 款 Google Play 应用累计下载逾 1,200 万次（其中 17 款被下架），McAfee Labs 于 2024 年 11 月 25 日再披露 15 款累计安装逾 800 万次（两批合计超 2,000 万次），且 2024 年 Q2 至 Q3 活跃应用及感染设备增长逾 75% · 主要活跃于拉丁美洲（墨西哥、哥伦比亚、秘鲁、智利）、东南亚与南亚（印度、印尼、泰国、越南、菲律宾、巴基斯坦、新加坡）及非洲（埃及、肯尼亚、尼日利亚、塞内加尔、坦桑尼亚、乌干达）；执法案例包括 2024 年 1 月秘鲁查处涉 300 余人的跨国敲诈呼叫中心（受害者至少 7,000 人）及 2024 年 5 月智利警方拘捕 25 余人（受害者超 2,000 人），2023 年智利媒体亦报道有受害者遭亲友骚扰勒索后轻生。
* **涉事软件与样本**：ESET 检出为 `Android/SpyLoan`、`Android/Spy.KreditSpy` 与 `Android/Spy.Agent` 变种，McAfee 检出为 `Android/PUP.SpyLoan` / `Android/SpyLoan.DE`。代表性 Google Play 涉事应用包括 `Préstamo Seguro-Rápido, seguro`（`com.prestamoseguro.ss`，100 万下载）、`Préstamo Rápido-Credit Easy`（`com.voscp.rapido`，100 万下载）、`RupiahKilat-Dana cair`（`com.rupiahkilat.best`，100 万下载）、`KreditKu-Uang Online`（`com.kreditku.kuindo`，50 万下载）、`com.aa.kredit.android`、`com.amorcash.credito.prestamo`、`com.truenaira.cashloan.moneycredit` 等。核心索取高危权限涵盖通讯录、短信（`READ_SMS`）、通话记录（`READ_CALL_LOG`）、相机（`CAMERA`）、定位（`ACCESS_COARSE_LOCATION`）、设备状态（`READ_PHONE_STATE`）、外部存储与日历；多款应用共享统一架构及含 `-gp` 路径特征的 HTTPS C2 基础设施（托管于 AWS、阿里云、Cloudflare 等云商）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒广告与伪造品牌引流，强制通过移动端 App 办理

* **行为序列与强迫交互**：
  1. 运营方在 Facebook、Twitter、YouTube 等社交平台投放“免门槛、高额度、极速审批”贷款广告，并辅以短信推广；部分应用直接冒用正规金融机构品牌（如哥伦比亚机构 RapiCredit 曾公开预警仿冒应用），或搭建假冒官网（盗用印度招聘平台 Instahyre 职位说明、他司办公环境照片及图库模特照片伪装董事会成员）以增强可信度。
  2. 涉诈应用同时投放于 Google Play、第三方商店及专用钓鱼网站（各渠道包体底层行为一致），且全部不提供网页端借贷入口——由于浏览器无法读取手机本地通讯录、短信与相册，攻击者刻意强制受害者安装原生 Android 应用。
  3. 为绕过 Google Play 金融服务政策审查，商店页面普遍虚报合规年化利率（APR）与 91–360 天还款周期，并使用刷出的虚假好评掩盖受害者控诉；仅在拉美部分强制披露总成本的地区暴露出高达 160%–340% 的真实年度总成本（TAC/CAT）。
* **真实诱骗原话 / 界面文案**：

> **【社媒广告与开屏诱导文案（McAfee Labs 披露）】**
> * Facebook 投放广告主打 `"High amount of loan"`（高额贷款），涉事应用名称如 `"Presta Facil: Revision Rapida"`（易贷：快速审核）。
> * 多款不同开发者名义的应用共用同一限时倒计时开屏模板，以多国语言宣称 `"85% approval rate"`（85% 放款通过率），借倒计时制造紧迫感促使用户仓促操作。

![阶段 1 实景（报告原图）：ESET 遥测 2023 年 1 月至 11 月 SpyLoan 检出趋势（7 日移动平均），呈现全年快速攀升态势](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-5173b450dc_62b56a9c.png)

#### 阶段 2：借 KYC 风控名义强索越权权限并校验属地手机号

* **行为序列与强迫交互**：
  1. 应用首次启动即弹出以“身份核验与反欺诈（KYC）”为包装的隐私协议，列举大量与常规贷款风控无关的高危权限（通讯录、短信、通话记录、媒体文件、存储、日历与相机），并声明拒绝授权则无法获得服务。
  2. 隐私条款通常由免费模板生成，联系邮箱多为 Gmail/Outlook 等免费个人邮箱，甚至出现涉埃及应用运营主体竟登记于印尼非法网贷黑名单的穿帮迹象；部分条款一边索要高危数据，一边自相矛盾地宣称“不收集敏感个人数据”。
  3. 同意条款后，应用通过预选目标国家区号的注册页发送短信一次性验证码（OTP），确保仅放行目标国家本地号码注册。
* **真实诱骗原话 / 界面文案**：

> **【隐私政策中的越权索权借口原话（ESET 披露）】**
> * 索取媒体文件权限：`"to conduct a risk assessment"`（“用于进行风险评估”）
> * 索取存储权限：`"to help submit documents"`（“用于协助提交资料”）
> * 索取短信权限（谎称仅限于金融交易短信）：`"to properly identify you"`（“用于准确识别您的身份”）
> * 索取日历权限：`"in order to schedule the respective payment date and the respective reminders"`（“用于安排相应还款日期及提醒”）
> * 索取相机权限：`"to help users upload required photo data"`（“用于协助用户上传所需照片资料”）
> * 索取通话记录权限：`"to confirm our app is installed on your own phone"`（“用于确认本应用安装在您本人手机上”）
>
> **【原文转述话术】**
> * 隐私条款明确威胁若不授予上述全部权限将无法提供贷款服务，从而迫使急需资金的用户交出整机隐私访问权。

#### 阶段 3：强制提交实名资料与后台加密窃取全量设备隐私

* **行为序列与强迫交互**：
  1. 手机号验证通过后，应用要求受害者填写家庭住址、联系方式、工作与收入证明、银行账户信息，并强制上传身份证正反面照片及本人自拍照。
  2. 与此同时，应用在后台静默采集通讯录、短信正文与收发信息、通话记录、日历日程、设备账号（含邮箱与社媒账号）、已装应用列表、下载目录文件元数据、相册图片 Exif 信息、Wi-Fi 与地理定位（含逆地理编码地址）及设备/传感器指纹，经加密后批量回传至远端 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除表单必填项之外的特定对话文案。

#### 阶段 4：隐形高息短贷陷阱与社交关系链暴力敲诈勒索

* **行为序列与强迫交互**：
  1. 实际放款时，受害者到手金额往往远低于约定额度并被扣收隐形费用，真实还款周期被大幅压缩至 5–7 天且利率畸高——例如 ESET 记录的一条用户投诉显示，借款 450 比索需在 5 天内连本带息偿还 999 比索（利息高达 549 比索，超过本金）。
  2. 即便受害者未真正申请贷款、审批未通过，或尚未到还款日期，催收人员及专门培训的地下呼叫中心便会动用前期窃取的通讯录、身份照片及经篡改或 AI 合成的不雅图片，向受害者及其亲友群发骚扰与羞辱信息，乃至发出人身安全与死亡威胁，迫使其支付巨额勒索款。
* **真实诱骗原话 / 界面文案**：

> **【催收威胁信息原话（ESET 披露受害者于 Facebook 公开的恐吓记录译文）】**
> * `"Is the debt you have worth your peace of mind and that of your loved ones? … Do you really want to put your safety at risk? … Are you willing to pay the consequences? You can get into a lot of problems, avoid a bad experience for yourself and those around you."`（“你欠下的债值得拿你和你所爱之人的安宁去换吗？……你真的要把自身安全置于危险之中吗？……你准备好承担后果了吗？你可能会惹上大麻烦，别给自己和身边人招来糟糕的经历。”）

---

### 真实样本静态逆向与代码对抗特征

* **模块化共享开发生态**：不同地区、不同开发商名义上架的 SpyLoan 应用在交互界面、权限引导流、加密库及 C2 通信路径（多呈现 `-gp` 路径结构）上高度同构，且隐私协议网页普遍由同一套动态 JS 前端框架加载渲染；部分样本还采用 Flutter 跨平台框架快速复刻变种，指向底层存在共享开发套件或黑产代理供应链。
* **加密混淆对抗静态检测**：相较早期明文实现，后期样本广泛引入代码混淆与对称加密（如 AES-128 配合 Base64），既用于加密外传的 JSON 隐私包，也用于加密隐藏 `resources.xml` 中的敏感内容提供者 URI（如短信库路径），以绕过静态权限与关键字扫描。
* **政策套壳与合规欺骗**：刻意在应用商店文案中声明合规利率与长于 60 天的还款周期，并附带看似完整的 KYC 隐私政策以通过官方商店审核，但在实际运行中通过强制性权限门槛与线下催收完全背离公开承诺。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Beware Predatory Fintech SpyLoan Apps](https://www.welivesecurity.com/en/eset-research/beware-predatory-fintech-loan-sharks-use-android-apps-reach-new-depths)
  * [McAfee Labs: SpyLoan Global Social Engineering Threat](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/spyloan-a-global-threat-exploiting-social-engineering)
