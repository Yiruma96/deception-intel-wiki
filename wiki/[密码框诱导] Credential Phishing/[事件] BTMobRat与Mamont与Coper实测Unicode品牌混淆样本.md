# [事件] BTMobRat / Mamont / Coper 实测 Unicode 零宽与异形字品牌混淆样本

* **攻击类型**：密码框诱导（仿冒银行/浏览器/视频文件的跨家族混淆对抗）
* **活跃时间与地区**：2025–2026 · 俄罗斯、巴西及欧洲（MalwareBazaar 实测下载）
* **涉事软件与样本**：本库已下载并静态逆向 **12 份实测 APK**：`mamont`（`com.ambervault.krymora5839` 零宽插空银行名、`VID_061125_27829`、`TelegramFix`、`Оплата штрафов` 交通罚款）；`BTMobRat`（`com.browserstack.uiautomation` 异形字 `'сіⲛе тѵ'`、`app.logic.system`、`org.dynamic.proxy`）；`Coper/Octo`（4 份全仿冒 `Chrome`，含 `homeworkout.homewosrkouts.noequipment`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. Unicode 混淆与文件伪装投递** | 在仿冒银行名 `Халва-Совкомбанк` 每字间插入零宽空格 `U+200B`，或用西里尔/科普特字母拼写 `'сіⲛе тѵ'` 仿冒 `Cine TV`，或把 APK 命名为聊天视频文件名 `VID_061125_27829` 与 `Оплата штрафов`（交通罚款缴纳）绕过字符串黑名单 | **【品牌仿冒 / 政务罚单诱饵】**<br>应用名直接伪装为「Халва-Совкомбанк」「Оплата штрафов（交通罚款缴纳）」「TelegramFix」「Google Chrome」 |
| **2. 单权限 Dropper 拆分载荷** | 16.8 MB 的 `BTMobRat` 母体 `com.browserstack.uiautomation`（`targetSdk=35`）仅申领 1 项 `REQUEST_INSTALL_PACKAGES`，二阶段载荷才申领 `SYSTEM_ALERT_WINDOW` + `CAMERA` + 内置 WebView 资产 | — |
| **3. 拦截短信 OTP 与覆盖层窃密** | `mamont` 与 `Coper` 同步申领 `READ_SMS` + `RECEIVE_SMS` + `CALL_PHONE` / `PROCESS_OUTGOING_CALLS`，结合内置 WebView 与覆盖层窃取银行凭据与验证码并回传 C2（如 `http://176.125.254.204:8080/errorlog`） | — |







### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Octo_Base64MultiLangChrome_0a2f1bde|[sample] Android_Octo_Base64MultiLangChrome_0a2f1bde（Octo银行木马假Google Chrome：DEX内Base64多语种四步教学HTML+土语无障碍描述）]]（`sha256:0a2f1bdec6df` · 本地APK与审计目录已落盘）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `BTMobRat` / `app.logic.system` | `87bb19f159db393f...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SYSTEM_ALERT_WINDOW` | [查看完整逆向](./samples/%5Bsample%5D%20BTMobRat_app.logic.system_87bb19f1.md) |
| `BTMobRat` / `com.browserstack.uiautomation` + `app.logic.system` | `93bef013bd472215...` | 西里尔+科普特异形字 `'сіⲛе тѵ'` + AOSP 测试密钥 + 一阶段单权 `REQUEST_INSTALL_PACKAGES`（`targetSdk=35`）释二阶段 0ms 全权无障碍 | [查看完整逆向](./samples/%5Bsample%5D%20BTMobRat_com.browserstack.uiautomation_93bef013.md) |
| `BTMobRat` / `com.plitto.autoscroll.autoclicker` | `acab58e34b52853c...` | 高危权限: `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20BTMobRat_com.plitto.autoscroll.autoclicker_acab58e3.md) |
| `BTMobRat` / `org.dynamic.proxy` | `2f45598480bc465f...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | [查看完整逆向](./samples/%5Bsample%5D%20BTMobRat_org.dynamic.proxy_2f455984.md) |
| `BTMobRat` / `org.phoenix.dashboard` | `ebd34996a2cc2c8d...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SYSTEM_ALERT_WINDOW` | [查看完整逆向](./samples/%5Bsample%5D%20BTMobRat_org.phoenix.dashboard_ebd34996.md) |
| `Coper` / `com.beginhigh19` | `841e432a41b96250...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.beginhigh19_841e432a.md) |
| `Coper` / `com.callfrom29` | `9a1ac04b85cc6f35...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.callfrom29_9a1ac04b.md) |
| `Coper` / `com.garden.iptvv` | `13e537945c4c4cd7...` | 高危权限: `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.garden.iptvv_13e53794.md) |
| `Coper` / `com.garden.iptvv` | `31b9511b3d9e5b89...` | 高危权限: `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.garden.iptvv_31b9511b.md) |
| `Coper` / `com.pagethan10` | `dc2a780f6abb9f0e...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.pagethan10_dc2a780f.md) |
| `Coper` / `com.round.mad` | `657a08262d88b166...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.round.mad_657a0826.md) |
| `Coper` / `com.unfair.tuition` | `2d07ed2671634c6c...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.unfair.tuition_2d07ed26.md) |
| `Coper` / `com.vwlantest93doodleoverlay` | `b61b36bfd72e3411...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.vwlantest93doodleoverlay_b61b36bf.md) |
| `Coper` / `com.wreck.chef` + `homeworkout.homewosrkouts` | `33ece839567eb2f2...` | 动静双证：真机解密 `assets/yYnsu.json` 死锁弹窗 `Find 'Chrome' / Set switch ON` + 拼写仿冒包降级 `targetSdk=28` 挂载三大服务与小米 `ACCESS_SECURITY_CENTER` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_com.wreck.chef_33ece839.md) |
| `Coper` / `homeworkout.homewosrkouts.noequipment` | `3eb051e277e74d61...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_SMS`, `RECEIVE_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20Coper_homeworkout.homewosrkouts.noequipment_3eb051e2.md) |

| `Mamont` / `com.ambervault.krymora5839` | `169756ed63e87525...` | 12 个 `U+200B` 零宽空格逐字插空伪装 `Халва-Совкомбанк` + `canTakeScreenshot=true` 无障碍 + 通知监听 + 9 项高危 DEX API | [查看完整逆向](./samples/%5Bsample%5D%20Mamont_com.ambervault.krymora5839_169756ed.md) |
### 汇聚信源与样本
- [`[sample] Mamont_Android16_Voting_a693dc74.md`](./samples/%5Bsample%5D%20Mamont_Android16_Voting_a693dc74.md) — 2025-11 Android 16（`targetSdk=36`）零无障碍实测（俄罗斯「投票」钓鱼 APK，纯靠 A4 通知监听 + 默认短信劫持 Tinkoff/Yandex/Alfa/MTS/VTB 五大银行 + NP Manager 南京证书）
- [`[sample] Coper_com.lessfire68_73aef1d8.md`](./samples/%5Bsample%5D%20Coper_com.lessfire68_73aef1d8.md) — 2026-02 实测样本（`Android Debug` + 南京 NP Manager 双重签名 + Android 14 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 录屏 + 三权全开 + `libgMepE.so` 零静态 DEX 壳）
- [Coper (`com.ublocked47tallcloud` / `16219c34`) — 2025 Binance币安ARC4双阶段原生加壳+先电池白名单后无障碍重拉弹窗实测逆向](samples/[sample]%20Coper_com.ublocked47tallcloud_16219c34.md)
- [BTMob (`com.rise.automatic.autoclicker.clicker` / `c8fa7301`) — 2026-12 Android 15科普特-西里尔同形字`сіⲛе тѵ`内存DEX投放器实测逆向](samples/[sample]%20BTMob_com.rise.automatic.autoclicker_c8fa7301.md)
- [BTMobRat (`01dfc974`) — 2026-12 畸形Manifest对抗+零亮度息屏控屏与3份加密HTML诱导页实测逆向](samples/[sample]%20BTMobRat_malformed-manifest_01dfc974.md)
- [Mamont (`droid.core.tools979` / `e679380c`) — 2025-09 Android 15 `Photo(11)` 零无障碍纯A4通知监听+俄语OEM手动授权模板实测逆向](samples/[sample]%20Mamont_droid.core.tools979_e679380c.md)
