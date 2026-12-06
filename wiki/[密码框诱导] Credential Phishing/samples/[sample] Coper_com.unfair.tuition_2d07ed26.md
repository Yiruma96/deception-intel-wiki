---
sha256: 2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c
family: "Coper"
package: "com.unfair.tuition"
app_name: "Chrome"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-10-17 21:40:49"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2d07ed2671634c6c\\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip"
sample_on_disk: true
---

# [样本剖析] Coper / com.unfair.tuition（`2d07ed267163`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2d07ed2671634c6c/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2d07ed2671634c6c\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk`)
> - 加密归档包：[2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c/](https://bazaar.abuse.ch/sample/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c/)
- **基础元数据**：文件名 `ChromeGuncelleme.apk` | 体积 `2,011,060` B | 标签 `apk, Coper, Octo, signed, TUR` | 首次捕获 `2025-10-17 21:40:49`
- **包结构与壳层特征**：应用名 `Chrome` | `minSdk=26` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 33 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.faculty.zreuctkootj`
- `com.faculty.p045n`
- `com.faculty.ycpsttrsga`
- `com.faculty.qwwhvefvya`
- `com.faculty.tzmjlgjfdqhfc`
- `com.faculty.p086v`
- `com.faculty.p062p`
- `com.faculty.p075m`
- `com.faculty.p090h`
- `com.faculty.p041j`
- `com.faculty.p078y`
- `com.faculty.p045l`

### Services（前 10 个）
- `com.faculty.p064q`
- `com.faculty.p092o`
- `com.faculty.LogSrv`
- `com.faculty.p072y`
- `com.faculty.p093e`
- `com.faculty.gxmctqsouzqgleg`
- `com.faculty.p014m`
- `com.faculty.vjqrcymgvl`
- `com.faculty.p024l`
- `com.faculty.p032n`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://cdn.myjar.app/Generic/magic_card_poof.lottie`
- `https://cdn.myjar.app/Generic/on_boarding_curtain_closing.lottie`
- `https://cdn.myjar.app/Generic/on_boarding_curtain_opening.lottie`
- `https://cdn.myjar.app/Generic/sad_hat.lottie`
- `https://cdn.myjar.app/android-images/weekly-magic-common/ic_finger_print_design.webp`
- `https://cdn.myjar.app/quest/quest_bg_fe_screen.png`
- `https://cookies2-ds.dev.otdev.org/request/v1/`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/Generic/confetti_from_top.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/Lending_Kyc/tick_with`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Hat_Idle_NoLights.lottie`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Idle_State_Optimized_Vertical.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Notification_Loop_Optimized.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding1.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding2.json`
- `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding3.json`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, install, overlay, chrome, security, verify, bank, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
