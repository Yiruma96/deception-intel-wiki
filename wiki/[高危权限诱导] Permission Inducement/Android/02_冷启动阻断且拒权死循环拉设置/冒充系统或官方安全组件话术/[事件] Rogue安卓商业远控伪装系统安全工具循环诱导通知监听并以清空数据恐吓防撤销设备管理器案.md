# [事件] Rogue安卓商业远控伪装系统安全工具循环诱导通知监听并以清空数据恐吓防撤销设备管理器案

* **攻击类型**：Android 商业移动远控木马（MRAT） · 权限死循环诱导与防撤权恐吓（通知监听 + 无障碍监控 + 设备管理器锁死）
* **活跃时间与地区**：2017 年初至 2021 年 1 月持续活跃（2019 年 8 月接手 DarkShades、2020 年 4 月 Rogue 曾遭泄露但持续售卖至 2020 年 9 月以后） · 面向全球地下市场商业分销（幕后运营者疑似源自印度，2020 年 4 月曾尝试拓展俄语暗网市场受挫） · 报告共披露 48 个关联样本哈希与 4 个 Firebase C2 实例
* **涉事软件与样本**：
  * **恶意家族与代码谱系**：`Rogue` MRAT，由暗网运营者 `Triangulum™`（别名 `Magicroot`）与开发者 `HeXaGoN Dev` 合作运作，整合自 `DarkShades`（源自 `Cosmos RAT`，主包名 `com.cosmos`）与 2017 年泄露的开源远控 `Hawkshaw v.1.17`。
  * **典型伪装名称与包名**：`Settings`（`com.demo.testing` / `com.hawkshawspy` / `com.services.deamon`）、`Google Play Service`（`com.demo.testinh`）、`Idea Security`（`com.demo.testing`）、`SecurIt`（`se.joscarsson.privify.spitfire` / `sc.phoenix.securit`）、`AppleProtect`（`se.spitfire.appleprotect.it`）、`Service`、`Buzz`（`org.thoughtcrime.securesms`）、`Wifi Pasword Cracker`、`wallpaper girls`、`Axgle`（`com.absolutelycold.axgle`）。
  * **C2 与高危权限**：滥用 Google Firebase（Cloud Messaging / Realtime Database / Cloud Firestore）作为通信信道，内置 `GUARDIAO`、`PHOENIX`、`SPITFIRE`、`AVIRTEK`、`HAWKSHAW` 账号配置，代表性 C2 节点为 `bald-panel[.]firebaseio[.]com`、`hawkshaw-cae48[.]firebaseio[.]com`、`spitfirepanel[.]firebaseio[.]com`、`phoenix-panel[.]firebaseio[.]com`；核心依赖设备管理器、无障碍服务与通知监听权限（代表样本 SHA-256：`1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976` 等 48 例）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地下商业分销与系统安全工具伪装投递

* **行为序列与强迫交互**：
  1. 幕后卖家 `Triangulum™` 自 2017 年起在暗网论坛培育声誉并推销安卓远控，2019 年起联手 `HeXaGoN Dev` 通过精装宣传册与虚假买家托儿营销，将整合后的 `Rogue` 商业化售卖给下游攻击者。
  2. 下游攻击者将 `Rogue` 打包伪装为 `Settings`、`Google Play Service`、`Idea Security`、`SecurIt`、`AppleProtect` 等系统设置或安全工具（亦见壁纸或 Wi-Fi 破解工具诱饵），诱导受害者下载安装。
* **真实诱骗原话 / 界面文案**：

> **【幕后运营者早期暗网分销预告原话】**
> * `"Hey there guys , i am almost done coding my application.Currently it has the following features , just send a text message to the target phone and it will execute the command."`（“大家好，我的应用快写完了。目前具备以下功能，只需向目标手机发一条短信就会执行指令。”）

![阶段 1 实景（报告原图）：幕后开发商 Triangulum 在暗网论坛发布初代安卓远控功能预告贴](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-e793704b6d_e9b045af.png)

#### 阶段 2：环境探测与循环弹窗强索高危权限

* **行为序列与强迫交互**：
  1. 应用启动后先比对系统预定义特征检测是否处于虚拟化分析环境，若命中则延迟或中止恶意逻辑。
  2. 在真实设备上依次向受害者索取设备管理器、无障碍服务及通知监听等全套高危权限；若有任何一项权限未获批，恶意软件会反复循环弹窗请求缺失权限，迫使用户妥协放行。
  3. 集齐全部所需权限后，立即隐藏桌面应用图标，转入后台隐蔽驻留。
* **真实诱骗原话 / 界面文案**：

> **【原文转述强迫授权机制】**
> * 报告指出，若未授予全部所需权限，Rogue 将反复向用户发起缺失权限请求，直至全部获批后立即隐藏应用图标以防卸载。

#### 阶段 3：设备管理器持久化与清空数据恐吓防撤权

* **行为序列与强迫交互**：
  1. 恶意软件将自身注册为 Android 设备管理器，阻断常规卸载路径。
  2. 当受害者发现异常并试图在系统设置中撤销其设备管理器权限时，Rogue 在撤权确认阶段触发极具威慑力的虚假擦除提示，制造“撤权即丢失全部手机资料”的恐慌心理，诱导受害者主动取消撤权操作。
* **真实诱骗原话 / 界面文案**：

> **【防撤销设备管理器恐吓弹窗原话】**
> * `"Are you sure to wipe all the data??"`（“你确定要清空所有数据吗？？”）

#### 阶段 4：Firebase 隐蔽控管与全维度通知/通话窃取

* **行为序列与强迫交互**：
  1. 借助无障碍服务持续记录用户的文本输入、焦点切换与界面点击行为，并打包回传云端。
  2. 注册独立通知监听服务捕获全部状态栏弹窗消息，按发送者、正文与时间戳存入本地数据库并定期上传 Firebase；针对 Facebook、Messenger、Instagram、WhatsApp、Skype、Telegram、Kik、LINE、Gmail 及微信（`com.tencent.mm`）等高价值社交通讯与邮件应用执行专项解析。
  3. 注册通话拦截接收器按云端黑名单自动挂断指定来电或去电，同时对全部通话录音并上传文件存储；结合远端指令支持窃取位置、短信、通讯录、本地文件及设备硬件画像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化整合与静默降噪配置**：Rogue 并非完全原创，而是将 `DarkShades`（`com.cosmos`）与开源 `Hawkshaw v.1.17` 拼接而成；支持通过清单字段 `APP_VERSION` 启用 `MINIMUM` 精简模式，主动关闭摄像头拍摄、录屏、截屏与外呼等高特征行为，以最小动静维持隐蔽窃密。
* **合法云基础设施滥用与事件监控**：全面依托 Google Firebase 服务（消息推送控管、实时数据库与云存储回传）将恶意流量混入常规谷歌服务通信；核心权限滥用集中在三类机制——无障碍用户事件捕获（`TYPE_VIEW_TEXT_CHANGED` / `TYPE_VIEW_FOCUSED` / `TYPE_VIEW_CLICKED`）、系统通知嗅探分类以及基于 `me.hawkshaw.receiver.CallReceiver` 的通话阻断与录音。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point Research: Going Rogue - a Mastermind behind Android Malware Returns with a New RAT](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat)
