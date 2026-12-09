# [事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据

* **攻击类型**：高危权限诱导（社交广告引流上架商店 + 无障碍服务全局窗口监听 + 悬浮覆盖层盗取金融凭据 + 录屏击键与短信拦截）
* **活跃时间与地区**：2018 年巴西大选期间起传播，至 2019 年 4 月持续活跃 · 巴西（仅 Google Play Store 渠道即累计超过 10,000 次安装）
* **涉事软件与样本**：
  * **恶意家族**：`BasBanke`
  * **伪装应用与商店分发马甲**：`CleanDroid`（Google Play 开发者名 `MatriFOT`，广告跳转域 `cleandroid.gplay.services`）、`Security QR Code Apk`（安全二维码扫描器）、`Férias Decolar` / `Férias Decolar Apk`（假冒旅行社优惠及 `Ticket Outback` 折扣券）、`Quem viu teu perfil` / `Quem viu teu perfil premium Apk`（仿 Facebook 访客查看器）、`Quem te visitou` / `QUEM VISITOU MEU PERFIL Apk`（仿 Instagram 访客查看器）
  * **高危权限与服务配置**：无障碍服务 `.execucoes`（部分在野变体刻意将 `canRetrieveWindowContent`、`canPerformGestures`、`isAccessibilityTool` 置为 `False`，仅保留全局窗口切换事件监听），共现 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`MediaProjection`
  * **C2 与相关域名（Securelist 披露）**：`dodothebest.esy.es`、`zalthome.esy.es`、`servcobranca.in`、`ibercob.com.br`、`rootcenter.com.br`、`royhols.com`、`autopecasecreta.com.br`、`investcerto.site`、`bancobrasil.mobi`、`citiapp.mobi`、`ltau.mobi`、`moduloempresa.com`、`noisquevoa.mobi`、`pagseguro.mobi`、`aplicativo-sms.com`
  * **报告披露参考哈希（MD5）**：`00de6f665a41be232a4df975944a2580`、`0f455547228459c65044845671c9de83`、`5ff98c27c34ec90c82bb46c28453e3e0`、`41301a295044410c41d547e6abc9a1a9`、`e1dfeee5bb82b27c5866da16063aa833`、`1aa0a4992168953a631a625ab181e236`、`11edce35dad85f3e188bfd13b718d19c`、`79cf391a3ae2477cd804c68850dba80d`、`6938b27cdbc5ac5e98fd2a34bde034a6`、`7e1bb73f514b6af7be16ab5bcb0efa5e`
  * **本地归档实样（SHA-256）**：
    * `coy.newring.fcb`（桌面名 `Quem viu teu perfil`）：`0e983d5cac17d44e1739695e894d8774170efbcf7dc11302c2a2a71ae64e1c6a`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0e983d5cac17d44e.apk`）
    * `igr.manobom.inla`（桌面名 `Quem te visitou`）：`0821c5c27d1ada3dcd1f57ebfee52cfeccec2857ef1ed73a04da40c40ec3acfe`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0821c5c27d1ada3d.apk`）
    * `camilo.whienal.coyzim`（桌面名 `Férias Decolar`）：`4ed7fdf504ddbff09f9ebe80856beb2dfdcaa18b43086317cec3017e11446a1a`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_4ed7fdf504ddbff0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交媒体广告投放与好奇心/实用工具引流

* **行为序列与强迫交互**：
  1. 攻击者通过 Facebook 付费赞助广告（Sponsored）和 WhatsApp 群发消息面向巴西 Android 用户大规模投流。
  2. 推广链接将受害者重定向至 Google Play 官方商店页面或第三方托管恶意 APK 的下载站，绕过用户对外部链接的戒心。
  3. 诱饵题材覆盖三类高频需求：手机安全清理与省流量优化（假版 `CleanDroid`）、社交账号“谁看过你的主页”窥私工具（仿 Facebook/Instagram），以及日常安全扫码（`Security QR Code Apk`）和真实旅行社/餐厅折扣优惠（`Férias Decolar` / `Ticket Outback`）。
* **真实诱骗原话 / 界面文案**：

> **【Facebook 付费广告文案（CleanDroid）】**
> * `"100% Grátis esse APP promete até 70% em economia de dados 3G/4G, protege seus arquivos contra vírus, otimiza seu celular limpando arquivos que provocam a lentidão. CleanDroid é um salva-vidas para aqueles que adoram música e vídeo, enviam muitas mensagens e trabalham em aplicações em seus celulares Android. Não perca tempo baixe e confira."`（直译：100% 免费，这款 App 承诺节省高达 70% 的 3G/4G 流量，保护文件免受病毒侵害，通过清理导致卡顿的文件优化手机……不要浪费时间，立即下载体验。）
> * `"#Único Aplicativo de segurança recomendado pelo GooglePlay!"`（直译：#GooglePlay 唯一推荐的安全应用！）
>
> **【社交窥私诱饵入口文案（实样 `coy.newring.fcb` 与 `igr.manobom.inla`）】**
> * `"QUEM TE VISITOU / Seja bem vindo !! / Descubra quem visitou seu perfil com nosso algoritimo inteligente."`（直译：谁访问了你 / 欢迎！！ / 用我们的智能算法发现谁访问了你的个人主页。）
> * `"QUEM TE VISITOU NO Instagram / SEJA BEM-VINDO! / DESCUBRA QUEM VISITOU SEU PERFIL COM NOSSO ALGORITMO INTELIGENTE"`（直译：谁访问了你的 Instagram / 欢迎！ / 用我们的智能算法发现谁访问了你的个人主页）

![阶段 1 实景（报告原图）：左侧为 Facebook 投放的 CleanDroid 恶意赞助广告（域名 cleandroid.gplay.services，宣称可节省 70% 3G/4G 流量与防病毒）；右侧为跳转后的 Google Play 商店页面（开发者 MatriFOT），通过虚假好评与功能截图诱导点击 INSTALAR。](../../../../assets/report_screenshots/p1_perm/securelist-com-92d22e3cce_18fe1b7c.png)

#### 阶段 2：借官方商店背书完成安装与本地单入口诱导启动

* **行为序列与强迫交互**：
  1. 受害者点击 Google Play 页面的绿色 `INSTALAR` 按钮或从第三方站点下载安装 APK；部分传播路径利用官方商店分发，以规避 Google Play Protect 拦截。
  2. 安装并首次打开应用后，界面刻意省略实际业务功能（无真实访客列表、旅行订票或清理扫描功能），仅在主屏展示单一主操作按钮（如 `Entrar pelo Facebook`、`ATIVAR RECURSO` 或 `ATIVAR`）。
  3. 用户一旦点击主按钮，应用即弹窗阻断流程，指示必须开启无障碍服务才能继续使用核心功能。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店展示与分发文案（CleanDroid）】**
> * `"Economize e aumente a velocidade seu pacote de dados 3G/4G"` / `"Limpe o cache e libere armazenamento"`（直译：节省并加速您的 3G/4G 流量包 / 清理缓存并释放存储空间）
>
> **【主屏单入口按钮文案（三份本地实样）】**
> * `"Entrar pelo Facebook"`（直译：通过 Facebook 登录，实样 `coy.newring.fcb`）
> * `"ATIVAR RECURSO"`（直译：激活功能，实样 `igr.manobom.inla`）
> * `"ATIVAR"`（直译：激活，实样 `camilo.whienal.coyzim`）

![阶段 2 实景（报告原图）：Kaspersky Securelist 披露的 BasBanke Google Play 分发矩阵，分别伪装成 Security QR Code Apk、Quem viu teu perfil premium Apk、Férias Decolar Apk 与 QUEM VISITOU MEU PERFIL Apk。](../../../../assets/report_screenshots/p1_perm/securelist-com-92d22e3cce_247f6991.png)

#### 阶段 3：模态框指路、伪造 Google Toast、TTS 语音播报与 1 秒重跳死循环诱开无障碍

* **行为序列与强迫交互**：
  1. **不可取消模态路径框**：点击主按钮后，应用弹出仅含确认按钮 `OK`（无取消/跳过选项）的对话框，用醒目绿色富文本指明三级系统路径。
  2. **多模态跨通道施压**：跳转系统无障碍设置列表的同时，应用一方面弹出以 `"Google Informa:"` 为前缀的伪造系统 Toast 提示，另一方面调用 Android `TTS`（文本转语音）引擎语音播报授权指引，从视觉与听觉双通道降低用户警惕。
  3. **服务详情页话术掩护**：无障碍服务详情页描述文案冒充“官方通用组件”或“防止优惠券被他人盗用的安全校验”。
  4. **1 秒高频 Timer 拒权回拉**：真机 UTG 测试证实，若用户在系统弹窗点击 `Deny` 拒绝授权并返回应用，`onResume` 与 1 秒 `Timer` 会立即重新弹出同一模态诱导框，持续施压直至用户妥协开启 `.execucoes` 服务。
* **真实诱骗原话 / 界面文案**：

> **【不可取消模态路径弹窗原话（实样 `coy.newring.fcb` / `igr.manobom.inla` / `camilo.whienal.coyzim`）】**
> * `"FACEBOOK ATIVAÇÃO / VOCÊ PRECISA ATIVAR O RECURSO PARA VER VISITANTES NO SEU PERFIL"`（直译：FACEBOOK 激活 / 您需要激活该功能才能查看个人主页访客）
> * `"VOCÊ PRECISA ATIVAR O RECURSO PARA UTILIZAR O PLUGIN"`（直译：您需要激活该功能才能使用插件）
> * `"Caso você tenha dificuldades, basta procurar o nome do aplicativo na próxima janela / Configurações > Acessibilidade > Quem viu teu perfil"`（直译：如遇困难，只需在下一窗口查找应用名称 / 设置 > 无障碍 > Quem viu teu perfil；对应变体替换为 `Quem te visitou` 或 `Férias Decolar`）
>
> **【伪造 Google 系统 Toast 前缀】**
> * `"Google Informa: Ative a permissão para..."` / `"Google Informa: Ative a permissão para Férias Decolar"`（直译：Google 通知：请为……开启权限）
>
> **【系统无障碍详情页伪装描述】**
> * `"Ativando o recurso você tem ativação do componente. * Veja quem visitou seu perfil * Fique atento a novas visitas * Em caso de duvidas procure nosso suporte * Aplicativo oficial da rede * Precisamos da permissão para localizar os visitantes"`（直译：激活该功能即可启用组件……* 网络官方应用 * 我们需要该权限来定位访客，实样 `coy.newring.fcb`）
> * `"Aplicativo oficial / Funcional em toda nossa rede / Precisamos da permissão para que o algoritmo seja realizado"`（直译：官方应用 / 在我们全网通用 / 我们需要该权限以运行算法，实样 `igr.manobom.inla`）
> * `"Ticket Outback / Ativando o recurso você tem ativação do seu ticket. * Varios ticket por semana * Descontos de 20R$ até 190R$ ... * Aplicativo oficial da rede Outback * Precisamos da permissão para evitar que seu ticket seja usado por outros clientes"`（直译：Outback 餐券 / 每周多张票券 / 20 至 190 雷亚尔折扣……* Outback 连锁官方应用 * 我们需要该权限以防您的票券被其他客户盗用，实样 `camilo.whienal.coyzim`）

![阶段 3 实景（本机实拍）：实样 coy.newring.fcb（0e983d5cac17）真机 UTG 实测全链路——展示仿 Facebook 访客入口页、绿色路径指引框、无障碍服务详情页及点击 Deny 拒权后 2 秒内被强制重拉同一诱导弹窗。](../../../../assets/samples/android/0e983d5cac17_utg_storyboard.png)

![阶段 3 实景（本机实拍）：实样 igr.manobom.inla（0821c5c27d1a）真机 UTG 实测全链路——以 Instagram 访客查看器为诱饵，单按钮 ATIVAR RECURSO 触发不可取消路径框，在系统弹窗点击 Deny 后反复重弹诱导框。](../../../../assets/samples/android/0821c5c27d1a_utg_storyboard.png)

![阶段 3 实景（本机实拍）：实样 camilo.whienal.coyzim（4ed7fdf504dd）真机 UTG 实测全链路——以 Férias Decolar 为壳并在无障碍详情页嵌入 Ticket Outback 折扣券防盗用话术，拒权返回后持续锁死在诱导框。](../../../../assets/samples/android/4ed7fdf504dd_utg_storyboard.png)

#### 阶段 4：假“省电 32%”遮罩安抚、防撤权拦截与网银凭据/卡密收割

* **行为序列与强迫交互**：
  1. **获权后正向假反馈安抚**：在 `igr.manobom.inla` 实样中，无障碍服务刚一开启，木马即展示伪造的系统电池省电优化提示，让受害者误以为授权确实带来了性能优化收益。
  2. **防撤权回弹**：若受害者后续试图进入系统设置撤销无障碍权限，恶意服务立即调用 `GLOBAL_ACTION_HOME` 或 `GLOBAL_ACTION_BACK` 强制退出设置页面。
  3. **多维度金融窃密与设备画像回传**：木马首先提取设备名称、IMEI 与手机号码等设备元数据回传远程 C2，以便欺诈分子后续在异地伪造受害者的合法设备登录环境；随后持续通过无障碍窗口事件、击键记录器、屏幕录制及短信拦截监控大量巴西金融机构 App 以及 Spotify、YouTube、Netflix 等热门站点（依据内置关键词清单触发），一旦目标网银切换至前台，即调用 `SYSTEM_ALERT_WINDOW` 弹出伪造输入界面，窃取网银登录凭据与借记卡/信用卡号。
* **真实诱骗原话 / 界面文案**：

> **【获权后假省电优化提示（实样 `igr.manobom.inla`）】**
> * `"Economia de Energia / Bateria ... 32% de economia"`（直译：节能模式 / 电池……省电 32%）

---

### 真实样本静态逆向与代码对抗特征

* **“零读屏、零手势”静态声明规避机制**：三份归档的 B4A 框架实样均将 `res/xml-v13/teste2.xml` 中 `.execucoes` 服务的 `canRetrieveWindowContent`、`canPerformGestures`、`isAccessibilityTool` 全部声明为 `false`，但保留无 `packageNames` 限制的全局窗口事件监听；借此在静态审计中伪装低风险，运行期只需捕获金融 App 切至前台的窗口状态切换事件，即可联动 `SYSTEM_ALERT_WINDOW` 悬浮覆盖层完成网银密码框窃密。
* **B4A 明文布局与改包残留指纹**：三份实样均未加壳（单 DEX 约 2.19–2.31 MB），`assets/pismaim.bal` 等布局与 `strings.xml` 文案明文可读；`igr.manobom.inla`（桌面名 `Quem te visitou`）的布局资产中仍残留上一轮钓鱼改包的 `"Outback Cupom"` 优惠券字样，与 `camilo.whienal.coyzim` 详情页的 `"Ticket Outback"` 话术直接同源。
* **核心诱导与反撤权代码锚点（三份实样实测）**：
  * 入口点击与前后台回拉：`coy.newring.fcb.main#_imageview2_click` / `#_activity_resume`、`igr.manobom.inla.main#_label2_click` / `#_vvvvvvvvvvvvvvvvv3()`（`Common.Msgbox` + `CSBuilder` 绿色居中路径文本）、`camilo.whienal.coyzim.main#_activity_resume`。
  * 1 秒高频重跳与伪 Toast / TTS 引导：`starter$ResumableSub_xSubirManoAPermissao#resume`、`starter#_timer1_tick`、`starter#_xmenssagem_a`（拼接 `"Google Informa:"` 字符串并调用 Android `TextToSpeech` 播报）。
  * 防撤权机制：在无障碍服务中监测设置界面回退，触发 `GLOBAL_ACTION_HOME` / `GLOBAL_ACTION_BACK`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BasBanke: Trend-setting Brazilian banking Trojan - Kaspersky Securelist](https://securelist.com/basbanke-trend-setting-brazilian-banking-trojan/90365)
* **真实下载样本**：
  * `0e983d5cac17d44e1739695e894d8774170efbcf7dc11302c2a2a71ae64e1c6a`（`coy.newring.fcb` / `Quem viu teu perfil`）— 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0e983d5cac17d44e.apk`
  * `0821c5c27d1ada3dcd1f57ebfee52cfeccec2857ef1ed73a04da40c40ec3acfe`（`igr.manobom.inla` / `Quem te visitou`）— 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_0821c5c27d1ada3d.apk`
  * `4ed7fdf504ddbff09f9ebe80856beb2dfdcaa18b43086317cec3017e11446a1a`（`camilo.whienal.coyzim` / `Férias Decolar`）— 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BasBanke_4ed7fdf504ddbff0.apk`
