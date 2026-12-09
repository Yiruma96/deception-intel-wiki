# [事件] Android 10通信安全特性演进（2026-12更新）：免READ_CALL_LOG来电筛选（CallScreeningService）与去电重定向API确立

* **攻击类型**：高危权限诱导与系统通信角色滥用（借免 `READ_CALL_LOG` 权限的来电筛选服务 `CallScreeningService` 静默屏蔽风控/反诈回拨，及利用去电重定向 `CallRedirectionService` 拦截修改外呼）
* **活跃时间与地区**：2026 年 12 月 4 日更新（对应 Android 10 / API Level 29 通信与系统特性基线）· 全球
* **涉事软件与样本**：平台机制与防御基线文档（未指向单一恶意样本包名或家族）；涉及关键接口、权限与组件包括 `CallScreeningService`（来电筛选与主叫识别 API）、`CallRedirectionService`、`READ_CALL_LOG`（不再强制申请）、`NEW_OUTGOING_CALL`（已弃用广播）、`foregroundServiceType`（含 `phoneCall`、`mediaProjection`、`location`、`dataSync`、`connectedDevice`、`mediaPlayback`）、`AccessibilityNodeInfo.isTextEntryKey()`、`getRecommendedTimeoutMillis()`、`MediaProjection`、嵌入式 DEX 直接运行机制及公共 Conscrypt API（`android.net.ssl.SSLSockets`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低权限需求伪装与防骚扰软件包装

* **行为序列与强迫交互**：
  1. 根据 Android Developers《Android 10 features and APIs》规范，Android 10 新增的来电筛选与主叫识别能力允许应用识别不在用户通讯录中的潜在骚扰来电并代用户静默拒接，且**免除申请 `READ_CALL_LOG` 敏感权限的要求**。
  2. 在高危权限诱导与反诈对抗场景中，欺诈或恶意应用可将自身包装为“不读取通话记录、注重隐私的纯净防骚扰/来电识别工具”，利用免 `READ_CALL_LOG` 带来的低敏感感知降低用户戒心，为后续获取系统通信控制权铺路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导授予来电筛选或去电重定向系统能力

* **行为序列与强迫交互**：
  1. 恶意应用引导用户将其配置为系统来电筛选（Call Screening）或去电重定向（Call Redirection）相关服务提供方。
  2. 随着 Android 10 正式弃用 `NEW_OUTGOING_CALL` 广播并以 `CallRedirectionService` API 替代，获得该接口能力的应用可在系统发起去电时介入修改呼出行为，甚至取消原定呼叫并经由 VoIP 通道重路由；若应用同时声明无障碍服务，Android 10 亦对无障碍快捷方式（手势导航下的双指上滑/双指上滑悬停、外接键盘 `Control+Alt+Z` 触发及对话框语音播报提示）与软键盘控制作出调整。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：盗刷或社工窗口期静默拒接陌生风控与劝阻来电

* **行为序列与强迫交互**：
  1. 当受害者处于诈骗分子的在线诱导或资金转移窗口期时，银行风控中心、支付平台或反诈部门通常会通过非通讯录内的官方坐席或专线号码回拨劝阻与核验。
  2. 恶意应用借助已获取的来电筛选能力，识别所有不在用户通讯录中的来电并将其判定为潜在骚扰电话，在后台**静默拒接**，使受害者端侧不响铃、不中断当前欺诈交互流程。
  3. 按照 Android 10 平台透明性机制，这些被拦截的来电信息仍会被系统作为“已拦截来电”写入通话记录（Call Log），但在持续语音洗脑或紧急操作诱导下，受害者往往难以第一时间主动翻查通话记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：去电劫持与多模态权限协同收割

* **行为序列与强迫交互**：
  1. 若受害者主动回拨银行或官方核验电话，配置了 `CallRedirectionService` 的恶意应用可拦截外呼意图，将其取消并重定向至攻击者控制的 VoIP 通话链路，完成“来电静默屏蔽 + 去电诱导劫持”的通信闭环。
  2. 同时，Android 10 要求前台服务必须显式声明 `foregroundServiceType`（如 `phoneCall`、`mediaProjection`、`location`、`dataSync`、`connectedDevice`、`mediaPlayback`），并新增音频播放捕获（Audio playback capture）及双应用共享音频输入（Sharing audio input）等能力，若被恶意前台服务滥用可进一步配合远程通话监听或屏幕捕获收割敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

基于 Android Developers 官方文档《Android 10 features and APIs》披露的平台安全增强与通信/交互核心接口机制：

* **通信拦截与去电重定向机制**：
  * **免 `READ_CALL_LOG` 来电筛选**：通过来电筛选与主叫识别 API 识别非通讯录来电并代表用户静默拒接；被拦截来电强制记录于系统通话记录（Call Log）以维持用户可见透明度，消除应用为提供筛选功能而索取 `READ_CALL_LOG` 权限的必要性。
  * **去电重定向替代方案**：`NEW_OUTGOING_CALL` 广播被正式弃用，由 `CallRedirectionService` API 接管，支持修改系统发起的呼出电话或取消呼叫并转由 VoIP 重路由。
* **安全增强与执行完整性机制**：
  * **直接从 APK 运行嵌入式 DEX**：Android 10 支持配置平台直接从 APK 文件运行未解压的嵌入式 DEX 代码，降低攻击者篡改本地已编译代码后被加载的风险。
  * **生物识别对话框增强**：支持生物识别能力预检、认证失败后回退至设备 PIN/图案/密码机制，以及面向隐式生物识别模态（如人脸认证）跳过二次确认提示的标志位。
  * **Conscrypt 公共 API 与 TLS 1.3**：原生支持 TLS 1.3（基准测试连接建立速度较 TLS 1.2 最高提升 40%）；新增 `android.net.ssl` 公共接口（如对应 `javax.net.ssl.SSLSocket` 的 `SSLSockets` 类），官方明确警示停止通过反射访问 TLS 内部接口以防触发后续非 SDK 接口限制。
* **无障碍与前台服务/系统控制特征**：
  * **无障碍新接口**：`AccessibilityNodeInfo.isTextEntryKey()` 用于识别键盘/按键节点；支持无障碍快捷方式弹窗启用语音提示（text-to-speech）；新增 `getRecommendedTimeoutMillis()` 支持用户自定义交互与非交互 UI 元素超时；启用手势导航时隐藏无障碍按钮，改为双指上滑/双指上滑并按住触发，外接物理键盘通过 `Control+Alt+Z` 触发。
  * **前台服务类型清单属性（`foregroundServiceType`）**：

| `foregroundServiceType` 值 | 对应业务场景示例 |
| :--- | :--- |
| `connectedDevice` | 监测可穿戴健身追踪设备 |
| `dataSync` | 从网络下载文件 |
| `location` | 继续由用户发起的定位相关操作 |
| `mediaPlayback` | 播放有声书、播客或音乐 |
| `mediaProjection` | 短时录制设备屏幕视频 |
| `phoneCall` | 处理正在进行的语音通话 |

  * **应用内系统设置面板（`Settings.Panel`）与 WebView 卡死检测**：支持通过 `Settings.Panel`（`ACTION_INTERNET_CONNECTIVITY`、`ACTION_WIFI`、`ACTION_NFC`、`ACTION_VOLUME`）在当前应用上下文内弹出系统设置面板；新增 `WebViewRenderProcessClient`（`onRenderProcessUnresponsive()` / `onRenderProcessResponsive()`）检测渲染进程无响应。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 10 features and APIs - Android Developers](https://developer.android.com/about/versions/10/features)
