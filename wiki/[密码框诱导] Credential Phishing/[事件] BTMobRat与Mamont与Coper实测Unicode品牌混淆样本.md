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

### 汇聚信源与样本
* 关联样本剖析：`wiki/[样本逆向报告] Sample Analysis/[sample] UnknownFamily_com.ambervault.krymora5839_169756ed.md`、`[sample] BTMobRat_com.browserstack.uiautomation_93bef013.md`、`[sample] BTMobRat_org.dynamic.proxy_2f455984.md`、`[sample] UnknownFamily_app.nklqr33.flqkfsr_6fa27245.md`、`[sample] Coper_homeworkout.homewosrkouts.noequipment_...`
