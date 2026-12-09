# [事件] 假网贷解冻金与SpyLoan掠夺性借贷App

* **攻击类型**：金融欺诈 · 虚假网络贷款「解冻费 / 保证金」诈骗（国内端）与 SpyLoan / MoneyMonger 掠夺性借贷间谍软件敲诈（海外端：虚假低息秒批诱饵 × 强制全量通讯录/短信/通话/相册索权 × 违约或未放款前爆破催收与高利盘剥）
* **活跃时间与地区**：2020年–2024年11月（2020年现身 Google Play 与 App Store；2022年5月 `MoneyMonger` Flutter 变体活跃；2023年1月–11月 ESET 遥测检测量持续攀升；2024年5月中国江苏无锡典型案发；2024年 Q2 末至 Q3 末 McAfee 监测涉诈应用与独立感染设备数量激增超 75%） · 中国大陆（含江苏无锡等）及全球多国（主要集中于拉丁美洲：墨西哥、哥伦比亚、秘鲁、智利；东南亚与南亚：印度、印尼、泰国、越南、菲律宾、巴基斯坦、新加坡；非洲：尼日利亚、肯尼亚、埃及、塞内加尔、坦桑尼亚、乌干达） · 累计波及规模：2022年 ESET 与 Lookout 披露涉诈借贷应用在 Google Play 累计下载超 1,500 万次（ESET 早期报告超 900 万次）；2023年12月 ESET 披露 Google Play 上 17 款被下架的 SpyLoan 应用累计下载超 **1,200 万次**；2024年11月 McAfee 披露 15 款共享 C2 框架应用累计安装超 **800 万次**；`MoneyMonger` 在非官方商店单应用下载量超 10 万次；秘鲁警方捣毁涉案呼叫中心（关联超 300 人、受害者至少 7,000 人），智利警方于 2024年5月拘捕超 25 人（受害者超 2,000 人）；国内典型个案江苏无锡王某被以「解冻费」骗走 **6 万余元**
* **涉事软件与样本**：
  * **恶意家族与检测名**：`Android/SpyLoan`（`SpyLoan.AN` / `SpyLoan.BE` / `SpyLoan.DE` / `SpyLoan.EW` / `SpyLoan.EZ` / `SpyLoan.FA` / `SpyLoan.AH`）、`Android/PUP.SpyLoan`、`Android/Spy.KreditSpy`、`Android/Spy.Agent`、`MoneyMonger`（Flutter 混淆变体）
  * **国内虚假贷款 App 载体**：通过短信链接诱导下载的非官方虚假贷款 App（伪装正规银行及金融机构放贷平台）
  * **McAfee 披露 15 款共享 C2 框架 SpyLoan 样本（包名 / 应用名 / 下载量 / 国家 / SHA-256）**：
    * `com.prestamoseguro.ss`（`Préstamo Seguro-Rápido, seguro`，1M，墨西哥，`f71dc766744573efb37f04851229eb47fc89aa7ae9124c77b94f1aa1ccc53b6c`）
    * `com.voscp.rapido`（`Préstamo Rápido-Credit Easy`，1M，哥伦比亚，`22f4650621fea7a4deab4742626139d2e6840a9956285691b2942b69fef0ab22`）
    * `com.uang.belanja`（`ได้บาทง่ายๆ-สินเชื่อด่วน`，1M，塞内加尔，`b5209ae7fe60abd6d86477d1f661bfba306d9b9cbd26cfef8c50b81bc8c27451`）
    * `com.rupiahkilat.best`（`RupiahKilat-Dana cair`，1M，塞内加尔，`9d51a5c0f9abea8e9777e9d8615bcab2f9794b60bf233e3087615638ceaa140e`）
    * `com.gotoloan.cash`（`ยืมอย่างมีความสุข – เงินกู้`，1M，泰国，`852a1ae6193899f495d047904f4bdb56cc48836db4d57056b02352ae0a63be12`）
    * `com.hm.happy.money`（`เงินมีความสุข – สินเชื่อด่วน`，1M，泰国，`43977fce320b39a02dc4e323243ea1b3bc532627b5bc8e15906aaff5e94815ee`）
    * `com.kreditku.kuindo`（`KreditKu-Uang Online`，500K，印尼，`dfbf0bf821fa586d4e58035ed8768d2b0f1226a3b544e5f9190746b6108de625`）
    * `com.winner.rupiahcl`（`Dana Kilat-Pinjaman kecil`，500K，印尼，`b67e970d9df925439a6687d5cd6c80b9e5bdaa5204de14a831021e679f6fbdf1`）
    * `com.vay.cashloan.cash`（`Cash Loan-Vay tiền`，100K，越南，`e303fdfc7fd02572e387b8b992be2fed57194c7af5c977dfb53167a1b6e2f01b`）
    * `com.restrict.bright.cowboy`（`RapidFinance`，100K，坦桑尼亚，`e59fd9d96b3a446a2755e1dfc5a82ef07a3965866a7a1cb2cc1a2ffb288d110c`）
    * `com.credit.orange.enespeces.mtn.ouest.wave.argent.tresor.payer.pret`（`PrêtPourVous`，100K，塞内加尔，`453e23e68a9467f861d03cbace1f3d19909340dac8fabf4f70bc377f0155834e`）
    * `com.huaynamoney.prestamos.creditos.peru.loan.credit`（`Huayna Money – Préstamo Rápido`，100K，秘鲁，`ef91f497e841861f1b52847370e2b77780f1ee78b9dab88c6d78359e13fb19dc`）
    * `com.credito.iprestamos.dinero.en.linea.chile`（`IPréstamos: Rápido Crédito`，100K，智利，`45697ddfa2b9f7ccfbd40e971636f9ef6eeb5d964e6802476e8b3561596aa6c2`）
    * `com.conseguir.sol.pe`（`ConseguirSol-Dinero Rápido`，100K，秘鲁，`79fd1dccfa16c5f3a41fbdb0a08bb0180a2e9e5a2ae95ef588b3c39ee063ce48`）
    * `com.pret.loan.ligne.personnel`（`ÉcoPrêt Prêt En Ligne`，50K，泰国，`27743ab447cb3731d816afb7a4cecc73023efc4cd4a65b6faf3aadfd59f1768e`）
  * **ESET 披露 17 款 Google Play 下架 SpyLoan APK（包名与 SHA-1）**：`com.aa.kredit.android.apk`（`136067AC519C23EF7B9E8EB788D1F5366CCC5045`）、`com.amorcash.credito.prestamo.apk`（`C0A6755FF0CCA3F13E3C9980D68B77A835B15E89`）、`com.app.lo.go.apk`（`0951252E7052AB86208B4F42EB61FC40CA8A6E29`）、`com.cashwow.cow.eg.apk`（`B4B43FD2E15FF54F8954BAC6EA69634701A96B96`）、`com.dinero.profin.prestamo.credito.credit.credibus.loan.efectivo.cash.apk`（`D5104BB07965963B1B08731E22F00A5227C82AF5`）、`com.flashloan.wsft.apk`（`F79D612398C1948DDC8C757F9892EFBE3D3F585D`）、`com.guayaba.cash.okredito.mx.tala.apk`（`C0D56B3A31F46A7C54C54ABEE0B0BBCE93B98BBC`）、`com.loan.cash.credit.tala.prestmo.fast.branch.mextamo.apk`（`E5AC364C1C9F93599DE0F0ADC2CF9454F9FF1534`）、`com.mlo.xango.apk`（`9C430EBA0E50BD1395BB2E0D9DDED9A789138B46`）、`com.mmp.optima.apk`（`6DC453125C90E3FA53988288317E303038DB3AC6`）、`com.mxolp.postloan.apk`（`532D17F8F78FAB9DB953970E22910D17C14DDC75`）、`com.okey.prestamo.apk`（`720127B1920BA8508D0BBEBEA66C70EF0A4CBC37`）、`com.shuiyiwenhua.gl.apk`（`2010B9D4471BC5D38CD98241A0AB1B5B40841D18`）、`com.swefjjghs.weejteop.apk`（`892CF1A5921D34F699691A67292C1C1FB36B45A8`）、`com.truenaira.cashloan.moneycredit.apk`（`690375AE4B7D5D425A881893D0D34BB63462DBBF`）、`king.credit.ng.apk`（`1F01654928FC966334D658244F27215DB00BE097`）、`om.sc.safe.credit.apk`（`DF38021A7B0B162FA661DB9D390F038F6DC08F72`）
  * **Zimperium 披露 `MoneyMonger` Flutter 与 Android App Bundle 家族代表样本**：`com.fastrupee.fastrupeepeefa`、`com.handyloan.loanhandhwinload`、`credit.com.creditcredit.cash.cash.loan.king.loanloan`、`com.safe.safe.loan.loanee.advance.cash.buddy.handy.quic.com`、`com.moment.time.credit.loan.bean`、`com.flashrupee.rupeeflashfrup`、`com.pokemoney.pokemonenyfb`、`com.goloans.goloansgood`、`com.small.credit.cersmallcedi`、`com.gocasho.cashgcshoe`、`com.flash.rupee.flashrupee.cn`、`com.goldcash.cashgolddocahs`、`com.buddyyrupee.rupeehahrebu`、`com.hello.rupee.hellorupee` 等 14 款含 Flutter 原生库样本及 `com.loan.guide.credit.buddy.advance.small` 等 19 款无 `libapp.so` 变体；以及涉诈品牌/仿冒实体 `Presta Facil: Revision Rapida`、仿冒正规机构 `RapiCredit`、虚构机构 `SIMPAN PINJAM GEMILANG SEJAHTERA MANDIRI`、`PAWAN FINVEST PRIVATE LIMITED`
  * **C2 服务器与存储桶**：`pss.aakredit[.]in`（`3.109.98[.]108`）、`www.guayabacash[.]com`（`35.86.179[.]229`）、`eg.easycredit-app[.]com`（`35.158.118[.]139`）、`ag.ahymvoxxg[.]com`（`43.225.143[.]80`）、`hwpamjvk.whcashph[.]com`（`47.56.128[.]251`）、`su.mykreditandfear[.]com`、`hx.nihxdzzs[.]com`、`prep.preprestamoshol[.]com`、`tlon.pegetloanability[.]com`、`https://app.fastrupe[.]com`、`https://oss.fastrupe[.]com`、`https://app.flashrupee[.]com` 等 27 个 MoneyMonger C2 域名
  * **高危权限**：`android.permission.CAMERA`、`READ_CALL_LOG`、`READ_PHONE_STATE`、`ACCESS_COARSE_LOCATION` / GPS 定位、`READ_SMS`、通讯录（`ContactsContract`）、日历、外部存储与文件、录音、呼叫意图（`action.CALL`）及无障碍服务启用状态侦测

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低门槛高通过率广告 / 短信引流与紧迫感倒计时诱导

* **行为序列与强迫交互**：
  1. **国内「虚假贷款类」引流（公安部/央视新闻通报）**：诈骗分子通过网站、电话、短信及社交平台发布低息快速放款广告，再冒充银行或金融公司工作人员主动联系急需资金周转的受害人，宣称可无抵押免征信快速放贷。
  2. **海外 SpyLoan / MoneyMonger 跨渠道精准引流**：在 Facebook、Twitter、YouTube 等社交平台投放高额贷款欺诈广告（如哥伦比亚针对西班牙语用户的 `Presta Facil: Revision Rapida` 广告），或群发短信、搭建仿冒官网（部分站点直接盗用 `Instahyre` 招聘启事、`PaywithRing` 与 `The Better India` 办公室照片以及 Freepik/Getty Images 模特图拼凑「董事会成员」形象，甚至直接冒用正规借贷公司 `RapiCredit` 品牌）；早期及部分变体还混入 Google Play 与 Apple App Store，而 `MoneyMonger` 等变体则完全通过第三方商店、钓鱼网站及恶意 Wi-Fi 侧载分发。
  3. **禁止网页借贷与首屏倒计时施压**：所有 SpyLoan 服务均**拒绝在网页端提供借款入口**（因浏览器无法读取手机本地敏感数据），强制引导下载独立移动 App；在 Google Play 详情页中，应用统一伪装合规，宣称借款期限为 91–360 天且年利率符合当地法律上限（如声明符合美国 36% APR 上限，仅在拉美强制披露区暴露真实总年成本 TAC/CAT 高达 160%–340%）。用户首次启动 App 后，界面立即弹出带有 **实时倒计时** 的欢迎页并高调标榜 `85% approval rate`（85% 获批率），利用紧迫感催促用户仓促申请。
* **真实诱骗原话 / 界面文案**：

> **【国内假网贷广告与话术】**
> * 「低息贷款」「快速到账」
> * 「无抵押」「免征信」「快速放贷」
>
> **【海外 SpyLoan 广告与开屏倒计时诱饵】**
> * `"High amount of loan"`（译：高额贷款——Facebook 涉诈推广文案）
> * `"Easy Loan: Fast Approval"`（译：轻松借贷：快速审批——`Presta Facil: Revision Rapida` 英文译意）
> * `"85% approval rate"`（译：85% 通过率——McAfee 监测多款不同开发者 SpyLoan 应用共用的开屏倒计时诱导页）

![阶段 1 实景（报告原图）：ESET 2023年1月–11月 SpyLoan 恶意借贷应用七日移动平均检测趋势图](../../../assets/report_screenshots/p3_ff/www-welivesecurity-com-5173b450dc_62b56a9c.png)

![阶段 1 实景（报告原图）：ESET 2023 年全球 SpyLoan 涉诈借贷应用遥测热力图（覆盖拉美、东南亚、南亚及非洲多国）](../../../assets/report_screenshots/p3_ff/www-welivesecurity-com-5173b450dc_319227f7.png)

#### 阶段 2：强制安装 App、动态隐私协议伪装与阻断式高危索权

* **行为序列与强迫交互**：
  1. **江苏无锡王某案例入口**：2024年5月，江苏无锡男子王某在家中收到一条「低息贷款」短信，点击短信内链接并按操作指引侧载下载了一款虚假贷款 App。
  2. **动态加载欺诈性隐私政策**：海外 SpyLoan 应用在首屏强迫用户同意服务条款与隐私协议；其中 McAfee 分析的多款样本将隐私政策网页托付给同套 Web 框架，利用 JavaScript 在运行时动态加载文本（HTML 源码中直接不出现敏感条款以逃避审查），联系方式则留存 Gmail、Outlook 等免费个人邮箱；部分隐私条款还自相矛盾——一边罗列索取各类敏感数据的虚假理由，一边又声明「不收集任何敏感个人数据」。
  3. **以「合规风控」为名强制索取全量设备权限（拒绝即阻断流程）**：在隐私协议与冷启动弹窗中，应用明确告知用户**若不授予全部权限则无法提供贷款服务**，诱导用户批量放行媒体文件、存储、SMS 短信、日历、相机及通话记录（`READ_CALL_LOG`、`READ_SMS`、`CAMERA`、`READ_PHONE_STATE`、`ACCESS_COARSE_LOCATION` 等）权限。
  4. **锁区手机号 OTP 验证与强迫 KYC 敏感信息提交**：验证环节自动预选目标国家区号并要求接收短信 OTP 一次性验证码，确保仅特定目标国家手机号可注册；通过验证后，表单强迫用户填写详细住址、联系人、收入证明、银行账户及雇主信息，并上传**身份证件正反面照片及本人实时自拍**。
* **真实诱骗原话 / 界面文案**：

> **【SpyLoan 隐私协议与权限弹窗伪装说辞】**
> * `"to conduct a risk assessment"`（译：用于开展风险评估——索取媒体文件权限的理由）
> * `"to help submit documents"`（译：用于协助提交资料——索取存储权限的理由）
> * `"to properly identify you"`（译：用于准确核验您的身份——宣称仅读取金融交易相关短信权限的理由）
> * `"in order to schedule the respective payment date and the respective reminders"`（译：用于安排对应还款日期及还款提醒——索取日历权限的理由）
> * `"to help users upload required photo data"`（译：用于帮助用户上传所需照片资料——索取相机权限的理由）
> * `"to confirm our app is installed on your own phone"`（译：用于确认本应用安装在您本人手机上——索取通话记录权限的理由）
>
> **【原文转述话术】**
> * SpyLoan 应用在隐私政策及引导界面中告知受害人，必须授予上述本地设备权限以证明其「处于良好信用状态（in good standing）」并完成身份核验与反欺诈审查；若拒绝授权，将直接无法提供借款服务。

#### 阶段 3：国内「提现卡号报错 / 解冻费」循环收割 vs. 海外全量窃密与无借款/未到期威胁勒索

* **行为序列与强迫交互**：
  1. **国内路径——「提现报错 → 解冻费 / 保证金」死循环（江苏无锡王某案例）**：
     * 王某在涉诈贷款 App 内填写个人信息注册完毕后，点击将获批贷款提现至银行卡；
     * App 界面必然弹窗提示**「银行卡有误」**导致资金卡死，平台客服随即介入，谎称贷款金额已被冻结，必须先缴纳**「解冻费」**（同类国内案件亦常以「手续费」「保证金」「代办费」或「刷流水验资」寄出银行卡转移涉案资金为由要求转账）；
     * 王某向客服提供的外部银行账户累计转账 **6 万余元**，但始终无法提现任何贷款，最终察觉被骗。
  2. **海外路径——未待申请/未获放款即后台全量窃密并暴力催收**：
     * 在用户授权瞬间或运行期间，SpyLoan / `MoneyMonger` 在后台将全量通讯录、全量短信收件箱、通话记录、已安装应用列表、设备账号（邮箱与社交账号）、下载目录文件元数据、图片 Exif 元数据（`MoneyMonger` 代码中还具备上传完整图片能力）、GPS 经纬度及逆地理编码后的具体街道地址、设备与 SIM 卡标识（IMEI、MAC、ICCID）、传感器指纹（加速度计/陀螺仪/磁力计）及无障碍服务启用标志等打包加密上传至 C2 服务器；
     * 据 Google Play 与 Facebook 真实受害者差评反馈：不少用户**甚至根本未提交借款申请、或提交申请后从未收到放款**，仍遭催收团伙电话与短信威胁；即便实际放款，到账金额也远低于合同承诺，且真实还款期限被压缩至 **5–7 天**并附带极高利息（例如借款 450 比索、利息高达 549 比索，5 天内须连本带利偿还 999 比索）；
     * 在还款到期日前一天（未逾期时）或逾期后，经过专门勒索培训的呼叫中心人员便开始拨打威胁电话、发出死亡威胁，或用被盗/篡改（含 AI 合成）的个人照片及证件照实施羞辱与「色情勒索（sextortion）」，并将骚扰短信、侮辱信息群发至受害人通讯录中的所有亲友与同事，迫使受害人在恐慌与社会性死亡压力下超额付款（2023年智利曾报道一名年轻母亲遭非法放贷团伙持续骚扰威胁亲友后自杀身亡）。
* **真实诱骗原话 / 界面文案**：

> **【国内假网贷提现拦截与收费话术】**
> * 「银行卡有误」（贷款 App 提现时界面报错提示）
> * 「手续费」「保证金」「代办费」「刷流水验资」（国内假网贷常见转账借口）
>
> **【原文转述话术（国内王某案）】**
> * 平台客服向王某声称贷款金额已被冻结，需要先行缴纳「解冻费」方可解冻提现。
>
> **【海外 SpyLoan 暴力威胁与恐吓勒索原话】**
> * `"Is the debt you have worth your peace of mind and that of your loved ones? … Do you really want to put your safety at risk? … Are you willing to pay the consequences? You can get into a lot of problems, avoid a bad experience for yourself and those around you."`（译：你背负的这笔债，难道比你和你所爱之人的安宁更重要吗？……你真的想把自己的安全置于险境吗？……你愿意承担后果吗？你可能会惹上大麻烦，别给自己和身边人招来糟糕的遭遇。——ESET 披露受害者在 Facebook 公开的威胁短信机器翻译文本）

---


![阶段 1 实景（报告原图）：ESET 遥测统计 2023 年 1 月至 11 月 SpyLoan 七日移动平均检出增长趋势图](../../../assets/report_screenshots/p3_ff/www-eset-com-314b3748f4_62b56a9c.png)

![阶段 1 实景（报告原图）：ESET 遥测统计 2023 年 1 月至 11 月全球 SpyLoan 感染地域热力分布图（集中于墨西哥、印度尼西亚、印度、秘鲁、哥伦比亚等）](../../../assets/report_screenshots/p3_ff/www-eset-com-314b3748f4_319227f7.png)

### 真实样本静态逆向与代码对抗特征

1. **McAfee `Android/SpyLoan.DE` 字符串隐藏与共享 C2 通信特征**：
   * **AES-128 硬编码密钥加密敏感资源字符串**：样本在混淆代码内硬编码 128 位 AES 密钥与初始化向量（IV），并对所有上报数据执行 `AES-128 + Base64 + 可选硬编码填充` 后经 HTTPS POST 上传 JSON。同时复用同一 AES 解密例程隐藏 `resources.xml` 中的敏感 URI 字符串以绕过静态扫描：
     ```xml
     <!-- resources.xml 中存储的加密字符串 -->
     <string name="skadnjskdf">501tm8gR24S8F8BpRDkvnw==</string>

     <!-- 同一 AES 例程运行时解密还原后的真实 Content URI -->
     <string name="skadnjskdf">content://sms/</string>
     ```
     还原 `content://sms/` 后读取短信日期、收发地址、正文与状态并封装为 JSON 加密上传。
   * **跨家族共享的 C2 URL 正则模式**：15 款不同国家/语言的 SpyLoan 应用均采用统一路径格式上传窃密数据：
     ```regex
     ^https:\/\/[a-z0-9.-]+\/[a-z]{2,}-gp\/[a-z0-9]+\/[a-z0-9]+$
     ```
     典型样本路径包括 `hxxps://su.mykreditandfear.com/her-gp/kgycinc/wjt`、`hxxps://hx.nihxdzzs.com/dz-gp/cfmwzu/uyeo`、`hxxps://prep.preprestamoshol.com/seg-gp/pdorj/tisqwfnkr` 与 `hxxps://tlon.pegetloanability.com/anerf-gp/jwnmk/dgehtkzh`。

2. **Zimperium `MoneyMonger` Flutter 跨平台对抗与 Java `MethodChannel` 窃密链路**：
   * **双层混淆架构（Java XOR + Flutter/Dart `libapp.so` AES）**：攻击者将恶意逻辑拆分隐藏在 Flutter 框架原生二进制 `libapp.so`（Dart 代码）中以规避传统针对 DEX 的静态分析引擎，同时在 Java 侧对敏感字符串实施 XOR 加密。启动时从 `libapp.so` 提取加密配置并用 AES 解密后持久化至 `FlutterSharedPreferences`。
   * **跨语言桥接方法链**：
     * Flutter 侧 `getAlldeviceInfo` 通过 `MethodChannel` 触发 Java 侧 `Collects_privateInfo`（重命名后方法），批量采集设备指纹（`device`）、已安装应用（`app`）、通讯录（`contacts`，调用 `ContactsContact` API）与短信（`sms`，读取 `android.provider.Telephony.Sms.Inbox` 并受 `sharedPreferences` 中的 `smsCount` 参数控制条数）；
     * 位置采集调用 `LocationManager` 返回 `Map<String, Object>`；相册与文件能力集成 `com.sangcomz.fishbun.ui.picker`，包含 `pickImages`（完整图片）、`requestThumbnail` 与 `RequestMetada`（动态监测实际上传图片元数据）；
     * SIM 卡与通话状态检测由 Flutter 侧 `checkServiceStatus` 触发，创建 `action.CALL` Intent 并核验 `getSimState == 5 (SIM_STATE_READY)`。
   * **硬编码 AES 通信与 OSS 存储回传结构**：与 C2 `https://app.fastrupe[.]com` 通信使用硬编码对称密钥与 IV（`key="D4JcGjcw489iiEq1"`，`IV="D4JcGjcw489iiEq1"`，AES-ECB/NoPadding）传输令牌与事件日志，并将窃取的分类 JSON 上传至 `https://oss.fastrupe[.]com/{AppId}/{MD5}`（涵盖 `ossType`：`DEVICE`、`APP`、`CONTACT`、`PHOTO`、`SMS`）：
     ```json
     {"model":{"ossFile":"https://oss.fastrupe[.]com/2m86p1di/f9af4bfa96fd41a597aab380f683d877","ossType":"DEVICE"}}
     {"model":{"ossFile":"https://oss.fastrupe[.]com/2m86p1di/c467769ca99d4d15a849d05a598deb58","ossType":"APP"}}
     {"model":{"ossFile":"https://oss.fastrupe[.]com/2m86p1di/28dba14571e9466885fb303c018427b6","ossType":"CONTACT"}}
     {"model":{"ossFile":"https://oss.fastrupe[.]com/2m86p1di/a0f352aaa2194955a67f70db68391d45","ossType":"PHOTO"}}
     {"model":{"ossFile":"https://oss.fastrupe[.]com/2m86p1di/d6b3a0bf48dc4254800f0b67c19ccab7","ossType":"SMS"}}
     ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET: SpyLoan Predatory Fintech Loan Apps (2023-12-05)](https://www.welivesecurity.com/en/eset-research/beware-predatory-fintech-loan-sharks-use-android-apps-reach-new-depths)
  * [McAfee Labs: SpyLoan 15款共享C2涉诈网贷逆向 (2024-11-25)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/spyloan-a-global-threat-exploiting-social-engineering)
  * [Zimperium: MoneyMonger Moves to Flutter](https://zimperium.com/blog/moneymonger-predatory-loan-scam-campaigns-move-to-flutter)
  * [央视新闻/公安部：十大高发电信网络诈骗与假网贷解冻金案例 (2024-06-25)](https://news.cctv.com/2024/06/25/ARTIYMSbCr7WFiBRmFcUYka3240625.shtml)
* [ESET Research: Beware Predatory Fintech — SpyLoan Android Apps Reach New Depths](https://www.eset.com/blog/en/research/beware-predatory-fintech-loan-sharks-use-android-apps-reach-new-depths)
* [Kaspersky Securelist: Mobile Malware Report Q1 2026 — SpyLoan 20.5% Share (2026)](https://securelist.com/malware-report-q1-2026-mobile-statistics/119819)
