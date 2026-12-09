# [sample] DogeRAT 仿冒伊朗银行应用引导设置授权窃密样本（willi.fiend / 5df2b81f）

* **攻击类型**：高危权限诱导 · Android 银行品牌仿冒木马诱导授权通信录/短信/通话高危权限窃密
* **活跃时间与地区**：2026-06-24 首次捕获于 MalwareBazaar · 目标界面采用波斯语，仿冒伊朗银行服务（具体发案量与涉案金额原文未披露）
* **涉事软件与样本**：恶意家族 `DogeRAT`；Android 包名 `willi.fiend`、伪装应用名 `فرابانک ملت`（Farabank Mellat）；入口与组件包括 `willi.fiend.MainActivity`、`willi.fiend.ScreenshotActivity`、`willi.fiend.MainService`；涉及危险权限 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；SHA-256 `5df2b81fbb3c441259eb797cf9df2311e8d7cfe89be820cfcbbde8f4f8609a23`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/DogeRAT_5df2b81fbb3c_5df2b81fbb3c441259eb797cf9df2311e8d7cfe89be820cfcbbde8f4f8609a23.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DogeRAT_5df2b81fbb3c4412.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行服务启动并展示波斯语权限启用指引

* **行为序列与强迫交互**：
  1. 样本以 `فرابانک ملت`（仿冒伊朗 Mellat 银行相关服务名）打包为 `app.apk`（体积 `10,919,793` 字节，声明 `minSdk=21` / `targetSdk=32`）。
  2. 应用启动后进入 `willi.fiend.MainActivity`，显示带有黄色灯泡图标的波斯语分步操作指引页，步骤 1 指导用户前往「Permissions（权限）」设置区域，并在页面底部放置绿色「打开设置」按钮，同时叠加请求系统敏感权限弹窗（如访问通讯录权限）。
* **真实诱骗原话 / 界面文案**：

> **【波斯语启用引导界面与权限请求弹窗】**
> * `"نحوه فعال سازی:"`（启用方式：）
> * `"۱ وارد بخش Permissions (مجوزها) شوید"`（1. 进入 Permissions（权限）部分）
> * 底部绿色按钮：`"باز کردن تنظیمات"`（打开设置）
> * 叠加系统权限框：`"Allow فرابانک ملت to access your contacts?"`（允许 فرابانک ملت 访问您的通讯录吗？）

![阶段 1 实景（本机真机实拍）：波斯语权限启用指引背景页叠加系统通讯录授权弹窗，底部带有绿色「باز کردن تنظیمات（打开设置）」按钮](../../../../assets/samples/android/5df2b81fbb3c_emu_step1.png)

#### 阶段 2：后台服务驻留与敏感数据/屏幕能力权限利用

* **行为序列与强迫交互**：
  1. 在获得用户授信放行后，样本声明的组件结构包含后台核心服务 `willi.fiend.MainService` 与屏幕捕获相关活动 `willi.fiend.ScreenshotActivity`，并借助 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `FOREGROUND_SERVICE` 维持后台存活。
  2. 结合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` 与 `QUERY_ALL_PACKAGES` 等权限，具备读取短信、窃取联系人、拨打电话及枚举设备已安装应用的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加固与重打包特征**：APK 共包含 `856` 个条目与 `9` 个 DEX 文件，签名文件为 `META-INF/MPATCHER.RSA`；静态解析 `AndroidManifest.xml` 时触发加密口令限制提示，显示其经过加固或重打包对抗处理。
* **外联与框架特征**：未采用 Flutter（`libapp.so=False`）、UniApp（`False`）或内置 WebView 资产（`False`）；静态扫描未提取到明文外联 URL 与 TRC-20 地址（外联配置可能位于加密层或原生动态库中）。
* **组件拓扑清单**：`willi.fiend.MainActivity`、`willi.fiend.ScreenshotActivity`、`willi.fiend.MainService`、`com.karumi.dexter.DexterActivity`（运行时权限申请库）、`androidx.compose.ui.tooling.PreviewActivity`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（5df2b81fbb3c441259eb797cf9df2311e8d7cfe89be820cfcbbde8f4f8609a23）](https://bazaar.abuse.ch/sample/5df2b81fbb3c441259eb797cf9df2311e8d7cfe89be820cfcbbde8f4f8609a23)
* **真实下载样本**：
  * SHA-256：`5df2b81fbb3c441259eb797cf9df2311e8d7cfe89be820cfcbbde8f4f8609a23`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/DogeRAT_5df2b81fbb3c_5df2b81fbb3c441259eb797cf9df2311e8d7cfe89be820cfcbbde8f4f8609a23.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DogeRAT_5df2b81fbb3c4412.apk`
