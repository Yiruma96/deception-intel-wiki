# [事件] Alien 集成TeamViewer远控与226应用覆盖Android银行木马

* **攻击类型**：高危权限诱导 · Android 银行木马与远控木马（MaaS + 无障碍自动化部署 TeamViewer 远控 + 226 款应用动态覆盖层 + 通知窃听与 2FA 窃密）
* **活跃时间与地区**：2020 年 1 月首次现身，2020 年 8 月 Cerberus 停服源码泄露后快速接棒扩量，关联在野样本持续活跃至 2023 年 3 月 · 西班牙、土耳其、德国、美国、意大利、法国、波兰、澳大利亚、英国等全球多国（覆盖印度 NPCI 交易密码场景） · ThreatFabric 汇总确认覆盖目标清单达 226 款全球银行、加密钱包、支付及社交应用
* **涉事软件与样本**：
  * **恶意家族与血缘**：Alien（基于 Cerberus v1 源码分支的 MaaS 银行木马，由独立开发者私密出租）
  * **涉事滥用合法远控软件**：TeamViewer Host（`com.teamviewer.host.market`，配合三星 Knox 组件 `com.samsung.klmsagent` 自动确认）
  * **报告披露伪装应用名、包名与 SHA-256**：
    * `InPost`（`gyciuhezywthjjmmchpkcr.ysa.pct`）：`3e10f55451e1573ccf66aa2adc6b4d95eea7c30bb3dd21f1f92a23394be5ce22`
    * `Bildirim`（`ldpgteqpernpguirqtltzsyegxj.edllabrcpucxwbbysloruoiaw.xmbzotblnfxjjbbatmnbluskpgw`）：`163c2cff8cd941dbce727de2df9df5fdfaaddde8f6d3db86270e2abf7e0ea19f`
    * `Flash Player`（`msqqqwokejyfwim.bzsotef.ftonpdptfkkfhcjxkrr`）：`dc215663af92d41f40f36088ec1b850b81092ea94a4a061a9ce88178daee965a`
    * `DHL`（`aciewtjnxbkcdxzhoabso.yhsxudbuwodnudkkrda.frlxqjezpmuisep`）：`df77910503d7fefae3915bb372455575e335b33e6a6f82f7cf8f5957c68daadb`
    * `e-Devlet`（`eglqpbffxahy.oefrmodhujop.tlk`）：`fd1d1e2dbca02997ce1905dc74f056a6906695f7f9ac5498edfff735a4c55bf9`
    * `MobdroTV`（`jbx.roagjksrlsxsmknhdrizttgrhs.fbf`）：`ba625262b247e4c79e729a83f53767c34fc0c25142eedbcc0e74f15d73c64090`
    * `AndroidUpdate11.18`（`okqfjhhtlohmgupciyhmoigta.fpt.yuddsjkkctjfmchocuqssqpiopy`）：`342a9f13097e57efc2324b1db53f77b058c3734d51448c497f543ad003201555`
    * `Fitness4Everybody`（`sfga.yyh.mgufpnpnxowplrotzbig`）：`4f1ff96fb54960d94e96fd605460408ad65ad300ee479088d0e27cdda073db5a`
    * `Google Update`（`com.gvluzgxhbpcq.xktgujarlepo`）：`a3a285cdfb69e2ba600df8cc9d028737e335d96d48b2083792f393010d59107e`
    * `Install`（`mnogftledxsehzfrsotw.wzwywztggscgfzmqyudxoql.snmewxuczyrzkocstclxtuqyohq`）：`2b2d0dd04e272ea821c114a8366efc7651c56a548af2d488d8616bb25682cb72`
    * `Player Sistem Güncelleme`（`njjmeghykw.okfhgnxldu.bncr`）：`0b5e264d4bda3add9a8a4fcc61ce00246779c0ac1bbfae9c916b1a1bf70c08b8`
    * `FitnessTrainer`（`dwqzh.mqqzinsqzn.ezkxcyjhtraxqupzrrfyosasecw`）：`ded0e1e544cf5d2ec7a0c27400eed0c45d26559756901c123df63cb83773672f`
  * **高危权限与目标范围**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`；覆盖清单包含 226 款全球主流银行、加密货币钱包（Coinbase、Blockchain Wallet、Airbitz、Mycelium、Luno、SpectroCoin）、支付工具（PayPal、Skrill、NETELLER、Payoneer）与通讯/邮箱/电商应用（Gmail、Outlook、Yahoo Mail、WhatsApp、Telegram、Facebook、Instagram、Twitter、Snapchat、Viber、Skype、eBay、Amazon、Netflix、Google Play）
  * **本地关联样本 SHA-256、证书与总库路径**：
    * `39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000`（包名 `com.escape.glad`，显示名 `video`，无障碍服务 `ojfiq`，设备管理 `fnz`，通知监听 `xjcpqhzmru` / `label="edxqppjkyu"`，签名证书 `CN=Android Debug, OU=Android, O=Unknown, C=US`；本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Alien_39ccc5d7009a_39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Alien_39ccc5d7009aefac.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多主题应用伪装投递与中性工具引流

* **行为序列与强迫交互**：
  1. 2020 年 1 月起，Alien 作者在地下论坛以私密租赁（MaaS）形式向不法分子提供自带远程桌面（论坛常泛称为 VNC）能力的 Android 银行木马；2020 年 8 月 Cerberus 停服后，原有租户批量迁移至 Alien。
  2. 租户针对不同国家/地区定制伪装载体，诱使受害者侧载安装包：常见伪装涵盖系统/播放器更新（`AndroidUpdate11.18`、`Google Update`、`Player Sistem Güncelleme`、`Flash Player`）、邮政物流与政务通知（`InPost`、`DHL`、`Bildirim`、`e-Devlet`）、流媒体与健身应用（`MobdroTV`、`Fitness4Everybody`、`FitnessTrainer`）以及中性安装/工具名（`Install`；2023 年 3 月在野实样 `com.escape.glad` 则直接使用极简中性名 `video` 规避品牌黑名单）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内功能绑定诱导开启无障碍与防卸载自保护

* **行为序列与强迫交互**：
  1. 应用运行后，以解锁播放、系统更新或功能正常运行为借口，引导受害者进入 Android 系统无障碍设置开启对应服务，随后隐藏应用图标并激活设备管理器权限防止手动卸载，同时具备模拟器检测能力。
  2. 在 `com.escape.glad`（`video`）实样中，Manifest 明文声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES` 等 35 项清单权限，其无障碍与设备管理组件采用短随机名（`ojfiq`、`fnz`）且留空或弱化描述字段，并将核心无障碍实现与引导逻辑封装在 `assets/Rk.json` 中于 `Application.attachBaseContext` 动态解密加载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（同序列系统机制参照）：影音与实用工具类应用以解锁播放为由循环弹窗引导前往无障碍列表并申请完全控制设备的 9 步流转参照](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 3：无障碍静默部署 TeamViewer 远控并自动授权登录

* **行为序列与强迫交互**：
  1. 取得无障碍权限后，Alien 接收主控端下发的应用安装指令，在受害者设备上安装合法的 TeamViewer Host 客户端（`com.teamviewer.host.market`）。
  2. 当控制端通过 RAT 专用 C2 通道下发 `connect_teamviewer` 指令并提供账号凭据后，Alien 利用无障碍权限监控 `com.teamviewer.host.market` 前台界面，自动向用户名框（`host_assign_device_username`）与密码框（`host_assign_device_password`）填入攻击者凭据并点击提交按钮（`host_assign_device_submit_button`）。
  3. 同时，木马通过无障碍自动点击 TeamViewer 弹出警示弹窗确认键（`android:id/button1`）；若遇三星设备弹出 Knox 许可（`com.samsung.klmsagent`），则自动勾选 `checkBox1` 并点击 `btn_confirm` 放行，随后切回桌面隐藏操作痕迹（`backX2()`）。
  4. 此外，Alien 还利用无障碍在系统设置页自动完成授权，强行开启通知监听权限（`BIND_NOTIFICATION_LISTENER_SERVICE`），绕过 Android 对高危权限必须由用户手动授予的安全限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：226 款金融应用动态覆盖、密钥窃取与远控同机盗转

* **行为序列与强迫交互**：
  1. **动态目标清单与局部 Web 覆盖层钓鱼**：Alien 支持租户向僵尸网络动态下发与更新目标列表（汇总观测已达 226 款全球银行、加密钱包、支付及社交应用），在目标应用启动时拉取 C2 下发的本地 HTML 注入页覆盖真实登录界面窃取账号密码。
  2. **全量按键记录、通知嗅探与 2FA 令牌窃取**：利用键盘记录器将窃密范围突破目标列表限制，同时通过通知监听服务全量上传状态栏通知，并针对 Google Authenticator（`com.google.android.apps.authenticator2`）遍历界面节点直接窃取动态口令。在 `com.escape.glad` 实样中还内嵌印度支付规则文件 `assets/npci/npci_otp_rules.json`（285 B），专门匹配 6–8 位 `OTP` 与 `Your Transaction Password`。
  3. **TeamViewer 实时远程接管盗刷（ATO）**：当设备支持 TeamViewer 完整控屏时（注：部分机型受限仅支持屏幕实时画面回传而无法远程点击），攻击者直接接管设备 UI，修改系统设置、安装/启动/卸载应用，并直接在受害者已登录的银行或加密钱包内执行转账；此外木马支持远控发短信、发起 USSD 请求、呼叫转移及远程锁屏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 2 实景（同序列系统机制参照）：系统运行权限申请与假冒安全扫描告警页诱导点击授权跳转无障碍设置的 8 步流转参照](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

### 真实样本静态逆向与代码对抗特征

* **TeamViewer 远控自动化接管逻辑（ThreatFabric 逆向还原）**：
  * Alien 将 RAT 服务与主命令处理器解耦并使用独立 C2 端点，支持 7 项 RAT 指令：`rat_disconnect`、`open_folder`、`uploadind_file`、`connect_teamviewer`、`open_team_viewer`、`send_settings`、`get_apps`。
  * 其无障碍模块针对 `com.teamviewer.host.market` 与三星 `com.samsung.klmsagent` 自动填表及点选确认的核心逻辑如下：
```java
if (this.packageNameLow.contains("com.teamviewer.host.market")) {
    AccessibilityNodeInfo tvUsername = A11yUtils.getById(eventLocal, "com.teamviewer.host.market:id/host_assign_device_username");
    AccessibilityNodeInfo tvPass = A11yUtils.getById(eventLocal, "com.teamviewer.host.market:id/host_assign_device_password");
    AccessibilityNodeInfo tvSubmit = A11yUtils.getById(eventLocal, "com.teamviewer.host.market:id/host_assign_device_submit_button");
    // 从 SharedPreferences 读取 C2 下发的 TeamViewer 账号密码并自动关闭确认/三星 Knox 授权弹窗
    if (this.tvStep == 0 && (A11yUtils.getById(eventLocal, "com.teamviewer.host.market:id/action_bar_root") != null
        && A11yUtils.getById(eventLocal, "com.teamviewer.host.market:id/buttonPanel") != null)) {
        this.tvStep = 1;
        AccessibilityNodeInfo btn1 = A11yUtils.getById(eventLocal, this.dec("android:id/button1"));
        if (btn1 != null) { this.a11y.clickButton(btn1); }
        AccessibilityNodeInfo checkBox1 = A11yUtils.getById(eventLocal, "com.samsung.klmsagent:id/checkBox1");
        AccessibilityNodeInfo btnConfirm = A11yUtils.getById(eventLocal, "com.samsung.klmsagent:id/btn_confirm");
        if (checkBox1 != null && this.tvStep == 1) {
            this.a11y.clickButton(checkBox1);
            this.a11y.clickButton(btnConfirm);
            this.tvStep = 2;
            Utils.start(this, "com.teamviewer.host.market");
        }
    }
    // 自动填充凭据并提交，必要时调用 backX2() 隐匿界面
    if (!this.tvUser.isEmpty() && !this.tvPass.isEmpty()) {
        if (tvUsername != null && !this.isTvUserSet) { A11yUtils.setText(tvUsername, this.tvUser); this.isTvUserSet = true; }
        if (tvPass != null && !this.isTvPassSet) { A11yUtils.setText(tvPass, this.tvPass); this.isTvPassSet = true; }
        if (this.isTvUserSet && this.isTvPassSet && !this.isTvSubmitted) {
            this.tvStep = 0;
            this.a11y.clickButton(tvSubmit);
            this.isTvSubmitted = true;
            if (this.utils.readPrefs(this, this.strings.RI).equals("true")) { this.backX2(); }
        }
    }
}
```
* **本地实测样本 `com.escape.glad`（`39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000`）静态结构特征**：
  * **基础体积与 DEX 结构**：APK 大小 `1,681,197` 字节，含 1 个未商业加壳的标准 DEX（`2,128,528` 字节），`minSdk=20` / `targetSdk=29`，使用调试签名 `CN=Android Debug, OU=Android, O=Unknown, C=US`，Manifest 明文声明 35 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。
  * **假 JSON 加密载荷与共享打包服务复用**：`assets/Rk.json`（`244,392` B）为高熵二进制伪装文件，在 `Application.attachBaseContext` 动态装载执行；包内同时携带 `assets/2.f93ccaa4.chunk.js`（`297,820` B）、`guppy-default.min.css`（`27,090` B）与 `assets/npci/npci_otp_rules.json`（`285` B，匹配 6–8 位 `OTP` / `Your Transaction Password`），与同期 Sova 样本存在同一加密打包服务资产复用痕迹。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Alien: The Story of Cerberus' Demise - ThreatFabric](https://www.threatfabric.com/blogs/alien_the_story_of_cerberus_demise)
* **真实下载样本**：
  * [MalwareBazaar: 39ccc5d7009aefac](https://bazaar.abuse.ch/sample/39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000/) | SHA-256: `39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Alien_39ccc5d7009a_39ccc5d7009aefac18891c70a16b857b98481d6f69800075e31900c4dc9ef000.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Alien_39ccc5d7009aefac.apk`
* [MalwareBazaar: 92961b73092ec235](https://bazaar.abuse.ch/sample/92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4/) | SHA-256: `92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Alien_92961b73092e_92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.zip`; `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Alien_92961b73092ec235.apk`
* 本地真实样本总库归档（SHA-256 `dc215663af92d41f40f36088ec1b850b81092ea94a4a061a9ce88178daee965a`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anubis_dc215663af92d41f40f36088ec1b850b81092ea94a4a061a9ce88178daee965a.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, RECEIVE_SMS, SEND_SMS
