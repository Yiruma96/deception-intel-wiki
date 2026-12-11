# [事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权

* **攻击类型**：Android 高危权限诱导 / 移动端恶意软件即服务（DaaS）勒索投递器与无障碍自授权攻击
* **活跃时间与地区**：2020 年（Check Point 深度曝光移动勒索演进，MalRadar 实样年份为 `2020`）；主要针对俄语及英语流媒体/视频下载用户群（含使用俄语 `Внимание` 诱导弹窗的东欧用户与内置假 FBI / 美国司法部 `$500 OneVanilla` 预付卡罚款页面的北美/英语用户）。（原始公开资料未披露具体总感染量与涉案总金额）
* **涉事软件与样本**：
  * **共同伪装载体**：所有实测样本桌面图标与名称均伪装为 `Video Player`（免费流媒体/视频播放器），无障碍服务伪装为不存在的系统组件 `Android Video Optimization` 或 `Streaming Video Optimization (SVO)`，共用高危权限 `BIND_ACCESSIBILITY_SERVICE` 与 `SYSTEM_ALERT_WINDOW`（部分变体共现标准 13 项权限配置）。
  * **实样 1（俄语双证全明文样本）**：包名 `gcoojdprtw.tsqrstjtdi.crwrnqoqur`（`targetSdk 26`，330KB 级明文 APK），入口 `orohspqojr`（`ReqPerm`），弹窗承载 `xqbbbwdsrq`，无障碍服务 `tfpnnoqcrp`；SHA-256：`05bbe4182b890c91ff96ef7bf39e5dd94feae83d5067ccdc9703a05278b9983d` · 本地总库路径：[Lucy_05bbe4182b890c91.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_05bbe4182b890c91.apk)
  * **实样 2（35 重换行 + 数字混写变体）**：包名 `co1m.andr53oid.gohpat`（330,735 字节），类名采用数字混写 `And53roid`、`Admin53Activity`；SHA-256：`4c8f0810c0071d199af5b1ab1a332a239a536ab96152abf5445bdee11e77e87d` · 本地总库路径：[Lucy_4c8f0810c0071d19.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_4c8f0810c0071d19.apk)
  * **实样 3（57 重换行 + 左缘悬浮遮罩变体）**：包名 `dtlrquunob.ntrbhppvnr.dbawnbxoxz`（321,982 字节），无障碍标签填充约 57 个连续换行符；SHA-256：`dac40ca71dab0a40ed4d7de64b463f7b91ecd473a279451788369087edfff8d0` · 本地总库路径：[Lucy_dac40ca71dab0a40.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_dac40ca71dab0a40.apk)
  * **实样 4（SVO 30 余行 + 假 FBI 勒索页变体）**：包名 `wcqrucdpzh.otstodvvsm.vrbnjqrsrr`（318,682 字节），伪装 `Streaming Video Optimization (SVO)`；SHA-256：`0a5a317859cc0cb52fbf80cb8fce9916cc113193fb56231711cc83a44601ba91` · 本地总库路径：[Lucy_0a5a317859cc0cb5.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_0a5a317859cc0cb5.apk)
  * **实样 5（`JobScheduler` + 40 换行 + 清空最近任务变体）**：包名 `uuctvbgtlb.nkoqrtdctt.unootbawgh`（321,814 字节）；SHA-256：`8f0befb9381f9b0b1253a07487456b585a2352bdbdd0e3cc2e17b29b489a8376` · 本地总库路径：[Lucy_8f0befb9381f9b0b.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_8f0befb9381f9b0b.apk)
  * **实样 6（5 秒延迟 + 假 FBI / 美国司法部勒索变体）**：包名 `co1m.andr53oid.gohpat`（321,139 字节），`Admin53Activity` / `Mon53itor` / `TestJob53Service`；SHA-256：`a4224502518b48bc02fe569055dd9cdb5c06b8355625482affcfab15911b9111` · 本地总库路径：[Lucy_a4224502518b48bc.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_a4224502518b48bc.apk)

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交/网页诱饵侧载与冷启动自禁用桌面图标

* **行为序列与强迫交互**：
  1. 攻击者通过社交软件及流媒体网页投递名为 `Video Player` 的侧载 APK，诱使正在寻找免费成人或流媒体播放工具的受害者安装。
  2. 受害者点击桌面 `Video Player` 图标冷启动后，应用故意不提供任何真实视频播放界面。启动器 Activity（如 `orohspqojr#onCreate`）加载空布局后立即调用 `a()` 执行 `PackageManager.setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED(2), DONT_KILL_APP(1))`，瞬间禁用并抹除自身桌面图标，切断事后直接从桌面卸载的路径。
  3. 与此同时，程序调用 `c.a(context)` 通过 `JobScheduler` 注册一个 **5 秒延迟**的持久化任务（如 `glukmrqfob` / `TestJob53Service`），并拉起常驻后台服务（`ppduosmcrx` / `Mon53itor`），准备在异步延迟后强行接管屏幕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（冷启动入口无可见引导文案，图标直接消失）。

#### 阶段 2：不可取消单按钮「视频流优化」阻断弹窗

* **行为序列与强迫交互**：
  1. 延迟到点或服务拉起弹窗承载 Activity（`xqbbbwdsrq` / `Admin53Activity` / `rsyqdappvn` / `nzpdotxvtw`）后，应用检测无障碍服务状态标志（如 `tfpnnoqcrp.b == false`）。
  2. 一旦确认尚未获权，应用立刻弹出硬编码 `setCancelable(false)` 的 `AlertDialog`（在 Android SDK < 23 设备上设置窗口类型为 `2010` 即 `TYPE_SYSTEM_ALERT` 悬浮窗），弹窗标题为 `"Внимание"` / `"Attention"` / `"Attention!"`，底部仅配置唯一的正向按钮 `"OK"`，彻底剥离「取消」「跳过」或「以后再说」选项，并锁死物理返回键与弹窗外部点击事件。
  3. 弹窗文案精准利用用户想要播放视频的即时需求，谎称必须开启系统级组件 `Android Video Optimization` 或 `Streaming Video Optimization (SVO)` 才能继续观看视频文件，点击唯一按钮 `OK` 即通过 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(8388608), 0)` 直跳系统无障碍列表。
* **真实诱骗原话 / 界面文案**：

> **【俄语不可取消单按钮诱导弹窗（`05bbe418` / `4c8f0810` / `dac40ca7`）】**
> * 标题：`"Внимание"`（注意）
> * 正文：`"Для того что бы продолжить просмотр видео файла, нужно включить Android Video Optimization (потоковую оптимизацию видео), пожалуйста включите ее."`（为了继续观看视频文件，需要开启 Android Video Optimization（视频流优化），请开启它。）
> * 按钮：`"OK"`（确定 — 唯一按钮）
>
> **【英语不可取消单按钮诱导弹窗（`0a5a3178` / `8f0befb9` / `a4224502`）】**
> * 标题：`"Attention"` / `"Attention!"`（注意）
> * 正文（`0a5a3178`）：`"To continue watching the video on your phone, you must enable Streaming Video Optimization (SVO), select it in the menu and turn it on!"`（为了继续在手机上观看视频，您必须启用 Streaming Video Optimization (SVO)，请在菜单中选择并将其打开！）
> * 正文（`8f0befb9`、`a4224502`）：`"To continue watching the video on your phone, you must enable Streaming Video Optimization(SVO), select line in the menu and turn it on!"`（为了继续在手机上观看视频，您必须启用 Streaming Video Optimization(SVO)，请在菜单中选择该行并将其打开！）

#### 阶段 3：30–57 重换行符挤出系统警告 + 开源长文语义稀释

* **行为序列与强迫交互**：
  1. 受害者进入系统 `Accessibility`（无障碍）列表后，恶意服务在 `DOWNLOADED APPS` 中呈现为 `Android Video Optimization` 或 `Streaming Video Optimization (SVO)`。
  2. 为规避系统高危风险提示，Lucy 在无障碍服务的 `android:label`（`@string/fake_label`）末尾暴力填充 **30 至 57 个连续换行符 `\n` 与空格，并在最末尾锚定一个英文句点 `.`**（防止 Android `TextView` 或 XML 解析器裁剪尾部连续空白）。当用户在系统无障碍列表或弹窗查看时，超长换行把下方本应展示的「可读取屏幕全部内容并代为操作」风险警告文本以及底部 `Allow / Deny` 按钮区域物理顶出屏幕可视区。
  3. 同时，服务详情页 `android:description` 填入超过 500 字符的无关英文长文，大谈「开源视频播放器相比专有软件无需采购门槛、免授权费、补丁与漏洞修复更及时」，利用语义稀释掩盖其真实读屏与手势操控意图。
  4. 部分高对抗变体（如 `dac40ca7`）还在获权交互阶段于屏幕左缘拉起悬浮遮罩辅助点击。
* **真实诱骗原话 / 界面文案**：

> **【视觉挤出型无障碍服务标签（`@string/fake_label`）】**
> * `"Android Video Optimization \n\n\n...(35~57 个连续换行符)...\n."`（`05bbe418`、`4c8f0810`、`dac40ca7`）
> * `"Streaming Video Optimization (SVO) \n\n\n...(30~40 个连续换行符与空格)... ."`（`0a5a3178`、`8f0befb9`、`a4224502`）
>
> **【开源播放器语义稀释长文（`@string/accessibility_service_description`）】**
> * `"Android Optimization must be enable, for play video in your phone. Video player offer some advantages over players developed with proprietary software. Many businesses and individual users prefer to go the open source route as it does away with the procurement barrier. Video players built with proprietary software use private source code and is offered via licensing where users need to pay for and agree to the different terms and conditions before being able to use the player. Given the vastly improved scrutiny around security, the availability of patches and bug fixes, open source video players are free to use without licensing fees and cumbersome, contracts. Some additional benefits include"`（为在手机上播放视频必须开启 Android Optimization。视频播放器相比专有软件播放器有一些优势：许多企业和个人用户倾向开源路线，因为免去采购门槛。基于专有软件的视频播放器使用私有源码并通过授权协议提供，用户需付费并同意各项条款方可使用。鉴于围绕安全性的充分审查以及补丁和漏洞修复的可用性，开源视频播放器可免费使用，无需授权费和繁琐合同。其他额外好处包括……）

![阶段 3 实景（本机实拍）：Lucy 样本（05bbe418）以俄语不可取消弹窗诱导进入无障碍列表，并在系统授权弹窗中利用 35 重换行将警告正文与按钮物理挤出可视区，拒权返回后在 +2.0s 与 +10.5s 死循环重弹](../../../../assets/samples/android/05bbe4182b89_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Lucy 样本（4c8f0810）数字混写类 Admin53Activity 弹窗与 35 重换行挤出系统风险警示实景](../../../../assets/samples/android/4c8f0810c007_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Lucy 高对抗样本（dac40ca7）升级至 57 个连续换行符将 Allow Android Video Optimization 授权警示彻底顶出视口，并在拒权后无限重弹](../../../../assets/samples/android/dac40ca71dab_utg_storyboard.png)

#### 阶段 4：拒权返回死循环重弹与 `CLOSE_SYSTEM_DIALOGS` 反逃逸

* **行为序列与强迫交互**：
  1. 若用户在系统无障碍授权确认框点击 `Deny` 或按 Back 返回，应用立刻触发 `xqbbbwdsrq#onActivityResult()`，无条件再次执行 `a()` 检查无障碍标志；只要 `b == false`，即刻重新弹出同一不可取消的俄语/英语弹窗。真机探针在 `+2.0s`、`+5.5s`、`+10.5s` 三次采样均实证持续重弹同一弹窗。
  2. 若受害者尝试按下 Home 键或打开最近任务栏逃离当前页面，注册在 `xqbbbwdsrq` 上的广播接收器 `xqbbbwdsrq$a.onReceive` 会监听 `ACTION_CLOSE_SYSTEM_DIALOGS` 主动 `dismiss()` 并 `finish()` 弹窗以防被系统清理留证，随后后台常驻服务 `tfpnnoqcrp.a()` / `ppduosmcrx` 及 `JobScheduler` 会在几秒内再次将诱导窗拉回前台，形成无休止死循环。

![阶段 4 实景（本机实拍）：Lucy 样本（0a5a3178）以 Attention 英文 SVO 弹窗阻断视频播放，30 余行换行挤出系统警告并在拒权返回 +2.0s / +10.5s 后循环重弹](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

![阶段 4 实景（本机实拍）：Lucy 样本（8f0befb9）经 JobScheduler 拉起 ReqPerm 并以 40 换行挤出警示，拒权后重复重弹同一 Attention! 弹窗](../../../../assets/samples/android/8f0befb9381f_utg_storyboard.png)

![阶段 4 实景（本机实拍）：Lucy 样本（a4224502）数字混写 Admin53Activity 延迟 5 秒弹出 SVO 弹窗并配 40 行换行挤出系统警告与拒权死循环](../../../../assets/samples/android/a4224502518b_utg_storyboard.png)

#### 阶段 5：获权后自动点击自授权悬浮窗并落地假 FBI / 司法部勒索锁屏

* **行为序列与强迫交互**：
  1. 一旦用户最终点开无障碍开关，系统回调 `tfpnnoqcrp#onServiceConnected()`：服务立即将全局状态 `b` 置为 `true`，并以 `exit=true` 启动 `xqbbbwdsrq` 使诱导弹窗自动销毁，同时调用 `setServiceInfo(flags=19, eventTypes=-1, notificationTimeout=100)` 开启全事件监听。
  2. 紧接着，`onAccessibilityEvent()` 通过 `findAccessibilityNodeInfosByText` 与 `performAction(16)` / `dispatchGesture` 按节点矩形坐标自动查找并点击系统授权弹窗中的 `"ALLOW"`、`"OK"`、`"DONE"`、`"CLEAR ALL"` 以及悬浮窗授权页的 `"Allow display over other apps"`、`"Permit drawing over other apps"`、`"If you don’t want"`，在用户无操作的情况下静默完成悬浮窗权限自授权并清空最近任务列表抹除痕迹。
  3. 取得全屏覆盖与悬浮控制权后，Lucy 部署二阶段勒索载荷或直接激活同包内置的执法勒索锁屏页（冒充 FBI 与美国司法部），锁死受害者屏幕并加密本地文件，胁迫受害者前往线下零售店购买价值 500 美元的 `OneVanilla` 预付卡输入卡密“缴纳罚款”以解锁设备。
* **真实诱骗原话 / 界面文案**：

> **【同包内置假 FBI / 执法罚款勒索页文案（`05bbe418` `strings.xml`）】**
> * `"To pay fine, you need purchase a OneVanilla Card $500 at any of these retail locations"`（为缴纳罚款，你需要到以下任一零售点购买一张 500 美元的 OneVanilla 预付卡 — `titleWhere`）
> * `"Enter the data to pay the fine"`（输入数据以缴纳罚款 — `Caption`）
> * `"Card sent for verification. If there are no problems with paying the fine, the device will unlock automatically."`（卡信息已发送核验。若缴纳罚款无问题，设备将自动解锁。 — `textSend`）

---

### 真实样本静态逆向与代码对抗特征

* **冷启动自隐身与持久化调度（`orohspqojr` + `JobScheduler`）**：
  * `orohspqojr#onCreate` 在加载界面后直接调用 `setComponentEnabledSetting(..., 2, 1)` 禁用自身 `LAUNCHER` 入口，再通过 `c.a()` 注册 5 秒延迟任务 `JobScheduler`（`glukmrqfob` / `TestJob53Service`）并启动常驻服务 `ppduosmcrx` / `Mon53itor`。
* **XML 能力声明隐瞒与运行时手势注入错配**：
  * 多份实样在无障碍 XML 配置（如 `res/xml/ytgpqornrt.xml`）中刻意**仅声明 `canRetrieveWindowContent="true"`，而隐藏 `android:canPerformGestures`**，但在 `classes.dex`（`tfpnnoqcrp#onAccessibilityEvent`）中硬编码了 `dispatchGesture` 坐标点击与 `performAction(16)` 节点点击代码，并硬编码自动匹配字符串 `"Allow display over other apps"`、`"Permit drawing over other apps"`、`"If you don’t want"`、`"DONE"`、`"CLEAR ALL"`、`"ALLOW"`、`"OK"`。
* **末尾句点防 `trim()` 视觉挤出技巧与 Leetspeak 混淆**：
  * 在 `res/values/strings.xml` 的 `fake_label` 中，末尾的 `.` 专门用于阻止系统组件渲染或 XML 解析器裁剪尾部连续 `\n`；在 `4c8f0810` 与 `a4224502` 变体中，开发者进一步采用数字混写（Leetspeak）将包名与关键组件命名为 `co1m.andr53oid.gohpat`、`And53roid`、`Admin53Activity`、`Mon53itor`、`TestJob53Service` 以逃避关键字静态匹配。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lucy's Back: Ransomware Goes Mobile (Check Point Research, 2020)](https://research.checkpoint.com/2020/lucys-back-ransomware-goes-mobile/)
* **真实下载样本**：
  * `Lucy` (`05bbe4182b890c91ff96ef7bf39e5dd94feae83d5067ccdc9703a05278b9983d`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_05bbe4182b890c91.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E4%BC%AA%E9%80%A0%E6%95%85%E9%9A%9C%E6%8A%A5%E9%94%99%E4%B8%8E%E7%B4%A7%E8%BF%AB%E6%81%90%E5%90%93%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Lucy_gcoojdprtw_05bbe418.md)
  * `Lucy` (`4c8f0810c0071d199af5b1ab1a332a239a536ab96152abf5445bdee11e77e87d`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_4c8f0810c0071d19.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Lucy_35NewlinesPushOffscreen_4c8f0810.md)
  * `Lucy` (`dac40ca71dab0a40ed4d7de64b463f7b91ecd473a279451788369087edfff8d0`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_dac40ca71dab0a40.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Lucy_57NewlinesLeftEdgeAutoClick_dac40ca7.md)
  * `Lucy` (`0a5a317859cc0cb52fbf80cb8fce9916cc113193fb56231711cc83a44601ba91`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_0a5a317859cc0cb5.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Lucy_SVO30NewlinesFBIRansom_0a5a3178.md)
  * `Lucy` (`8f0befb9381f9b0b1253a07487456b585a2352bdbdd0e3cc2e17b29b489a8376`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_8f0befb9381f9b0b.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Lucy_SVOJobSchedulerAutoOK_8f0befb9.md)
  * `Lucy` (`a4224502518b48bc02fe569055dd9cdb5c06b8355625482affcfab15911b9111`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_a4224502518b48bc.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E8%99%9A%E5%81%87%E8%B7%A8%E7%95%8C%E5%88%A9%E7%9B%8A%E8%AF%B1%E9%A5%B5%E6%88%96%E6%95%99%E5%94%86%E5%85%B3%E9%97%AD%E5%AE%89%E9%98%B2%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Lucy_SVO5sDelayLeetspeak_a4224502.md)
