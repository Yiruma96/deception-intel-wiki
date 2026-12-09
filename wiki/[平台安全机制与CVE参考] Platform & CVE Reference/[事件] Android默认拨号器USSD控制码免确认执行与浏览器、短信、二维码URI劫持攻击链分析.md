# [事件] Android默认拨号器USSD控制码免确认执行与浏览器、短信、二维码URI劫持攻击链分析

* **攻击类型**：高危权限诱导（默认组件信任边界绕过） / Android 默认拨号器 USSD 控制码注入与 URI 跨应用劫持攻击
* **活跃时间与地区**：2012 年（HKCERT 首次披露 Android 拨号器 USSD 漏洞）至 2014 年 9 月（印度 Maulana Azad National Institute of Technology 取证分类研究发表） · 全球范围（研究实验在印度 MANIT Bhopal 基于 13 台三星 Android 设备开展） · 定量指标：实验随机触发 USSD 攻击 **400 次**，采集原始系统日志 **19,500 条**（每台设备约 1,500 条），预处理构建 **5,100 条**取证模型数据集；所提决策树分类模型在 3 折交叉验证中实现 **90.98%** 的总体识别准确率（各轮分别为 90.98%、91.78%、89.55%、89.37%、92.33%、91.89%，首轮识别恶意活动召回率 92%、特异度 88.18%）
* **涉事软件与样本**：
  * **受影响载体与组件**：Android 预装默认拨号器（Default Dialer）、预装浏览器（如 `com.android.browser` / `com.android.browser/.BrowserActivity`）、短信应用（SMS）、二维码扫描器（QR code reader）
  * **测试机型**：13 台三星（Samsung）Android 设备
  * **核心利用机制**：通过 `tel:` URI 等统一资源标识符（URI）透传 USSD 控制码（如设备 IMEI 查询码 `*#06#`、高危恢复出厂设置擦除指令 `*2767*3855#` 及运营商特权控制码）
  * **关联引用恶意应用示例**：研究在 Android 攻击分类中提及伪装游戏应用 `Finger Hockey`（窃取用户信息外传服务器）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造含 USSD 控制码的恶意 URI 诱饵

* **行为序列与强迫交互**：
  1. 攻击者在恶意网页 HTML 代码（论文 `Fig. 1. HTML Code for the Dialer` 所示）、诱骗短信或二维码载荷中嵌入带有特定 USSD（Unstructured Supplementary Service Data，非结构化补充业务数据）控制码的统一资源标识符（URI）。
  2. USSD 控制码原本用于运营商与终端服务功能（如查询设备 IMEI 号的 `*#06#`、LCD 测试菜单、流量使用状态等），但攻击者可将其替换为破坏性设备控制码（如触发出厂重置并清空全部数据的 `*2767*3855#` 或锁死 SIM 卡的指令）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（论文以取证日志分析与技术验证为主，未引用具体钓鱼文案）。

#### 阶段 2：借浏览器、短信或二维码扫描跨应用拉起默认拨号器

* **行为序列与强迫交互**：
  1. 当受害者通过 Android 浏览器访问恶意 HTML 网页、点击短信内链接或使用二维码扫描器扫码时，前端应用会直接解析并传递该 URI。
  2. 在 Android 系统日志（Event Log）中，该跨应用跳转留下清晰的连续行为指纹：`browser_page_loaded`（网页加载，对应日志标签 `am_proc_start` 启动 `com.android.browser/.BrowserActivity`）随后引发当前 Activity 挂起（`pause_activity`）并立即向系统默认拨号器发送新 Intent（`new intent for dialer`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：默认拨号器未做用户二次确认校验而静默接收

* **行为序列与强迫交互**：
  1. 由于存在输入校验缺陷的 Android 默认拨号器未对来自第三方应用或外部 URI（如浏览器、SMS、QR 码阅读器）传入的 USSD 控制码实施拦截或前置用户确认弹窗，系统直接信任并接收了来自外部 Intent 的 USSD 字符串。
  2. 该路径属于典型的输入注入攻击（Input Injection Attack），攻击链全程无需攻击者事先获取额外高危运行时权限，即可利用系统预装默认拨号器的合法地位完成跨组件边界调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免确认执行 USSD 指令导致数据抹除或 SIM 锁死

* **行为序列与强迫交互**：
  1. 有缺陷的默认拨号器在不提示用户确认的情况下直接执行传入的 USSD 指令。
  2. 若传入 `*#06#`，屏幕直接触发显示设备 IMEI 号；若攻击者嵌入的是 `*2767*3855#` 等高危指令，设备将立即执行恢复出厂设置，导致用户全部本地数据被彻底抹除；同理还可能触发 SIM 卡被锁死（Lock the SIM card）并造成直接经济与数据损失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 取证日志采集与行为指纹特征（来自论文 Section 4–5）**：
  * **日志采集命令（无需 Root 权限）**：
    ```bash
    adb shell logcat -v threadtime -b events > eventlog.txt
    adb shell logcat -v threadtime -b main > eventlog.txt
    ```
  * **典型 Event Log 攻击前置轨迹（Table 1 & Fig. 2）**：
    ```text
    04-01 12:43:33:757  1468  am_proc_start : 2703,10073,com.android.browser,activity,com.android.browser/.BrowserActivity
    ```
  * **10 条日志窗口关联分类规则（Section 5.E）**：在 `browser_page_loaded` ($B_L$) 发生后的后续 10 条日志窗口内，关联提取 `pause_activity` ($P_A$) 与 `new intent for dialer` ($N_I$)，各属性信息增益分别为 $\text{Gain}(N_I) = 0.9607$、$\text{Gain}(B_L) = 0.8904$（$P_A$ 为信息增益最高根节点）：
    1. 恶意活动（$M_{Act}$）：$P_A \land N_I \land B_L \implies M_{Act}$（网页加载后依次触发页面挂起与拉起拨号器新 Intent）
    2. 可疑活动（$S_{Act}$）：$P_A \land N_I \land \neg B_L \implies S_{Act}$（非浏览器加载引发的其它应用挂起并尝试调用拨号器）
    3. 正常用户活动（$N_{Act}$）：$\neg P_A \implies N_{Act}$
    4. 优先级中断活动（$PI_{Act}$）：$P_A \land \neg N_I \implies PI_{Act}$

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Forensic Model to Classify Android Device Activities (Default Dialer USSD Analysis) - ResearchGate](https://www.researchgate.net/publication/265378629_Forensic_Model_to_Classify_Android_Device_Activities)
