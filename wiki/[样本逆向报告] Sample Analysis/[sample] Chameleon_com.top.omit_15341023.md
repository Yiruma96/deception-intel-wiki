---
sha256: 153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa
family: "Chameleon"
package: "com.top.omit"
app_name: "CoinSpot"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2023-04-13 13:03:54"
analyzed_at: 2026-12-03
---

# [样本剖析] Chameleon / com.top.omit（`153410238d01`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa/](https://bazaar.abuse.ch/sample/153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa/)
- **基础元数据**：文件名 `CoinSpot.apk` | 体积 `3,757,957` B | 标签 `android, apk, banking, chameleon, signed` | 首次捕获 `2023-04-13 13:03:54`
- **包结构与壳层特征**：应用名 `CoinSpot` | `minSdk=16` / `targetSdk=26` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 46 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`res/xml-v18/accessibility.xml, res/xml/accessibility.xml, res/xml-v22/accessibility.xml`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.c52fdb30f146204e6de8395c8b8b264.c350957d527728558f578357b1264e5`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.c52fdb30f146204e6de8395c8b8b264.c5b1d1bffd33fe7c4ac088922b8f670`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.c52fdb30f146204e6de8395c8b8b264.c54f03ef631a5d394404e8ecabc6982`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.c52fdb30f146204e6de8395c8b8b264.c5d108dea146d675ef9710d8e41294f`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.ce595569e1772753d7206fc9bc88685.c52fdb30f146204e6de8395c8b8b264.cd19ab3e49628d6448b055cce0ae916`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.c52fdb30f146204e6de8395c8b8b264.cd33418a7661b4bf8f2fdaf02b3562b`

### Services（前 10 个）
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.cfcc2e5bb466c9c6f965704bd23081d.c00b37181c49dd4fdde0ab73e40fe87`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.ce595569e1772753d7206fc9bc88685.cfcc2e5bb466c9c6f965704bd23081d.c062d066595b76880970bb2492774c9`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.cfcc2e5bb466c9c6f965704bd23081d.ca53b5f520cb349e4bd1ee43ea2c87b`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.cfcc2e5bb466c9c6f965704bd23081d.c09935cdf06feabeab11cc500b130af`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.cfcc2e5bb466c9c6f965704bd23081d.cc85ed47ec674d65031474e7061ae1c`
- `c7ed26b86c5eb59e8be0304c202fe6c.cc115b262b452233c6d92952284213c.cfcc2e5bb466c9c6f965704bd23081d.c2297b5d5d9222020f7ad193d83798d`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://analytics.rayjump.com`
- `https://appmetrica.yandex.com/docs/troubleshooting/other.html`
- `https://appmetrica.yandex.ru/docs/mobile-sdk-dg/push/android-initialize.html`
- `https://cdn-adn-https.rayjump.com/cdn-adn/v2/portal/19/08/20/11/06/5d5b63cb457e2.js`
- `https://check.rayjump.com`
- `https://cn-magnet.rayjump.com/mini/scheme`
- `https://configure.rayjump.com`
- `https://d1tru86qrby720.cloudfront.net/hostsetting`
- `https://detect.rayjump.com/mapi/find`
- `https://detect.rayjump.com/mapi/result`
- `https://lazy.rayjump.com`
- `https://mtg-native.rayjump.com/omsdk/omsdkjs_common_js.txt`
- `https://net.rayjump.com`
- `https://play.google.com/`
- `https://play.google.com/store/apps/details?id=`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, pin, otp, install, chrome, security, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `153410238d01773e5c705c6d18955793bd61cb2e82c5c7656e74563bb43b3ffa.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
