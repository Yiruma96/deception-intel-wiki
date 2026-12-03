---
sha256: 810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e
family: "Hydra"
package: "com.pkuanumwk.vxoygooio"
app_name: "Play Store"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-04-03 06:49:43"
analyzed_at: 2026-12-03
---

# [样本剖析] Hydra / com.pkuanumwk.vxoygooio（`810926f89430`）

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/](https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/)
- **基础元数据**：文件名 `Play_Store.apk` | 体积 `6,453,112` B | 标签 `apk, Hydra, signed` | 首次捕获 `2026-04-03 06:49:43`
- **包结构与壳层特征**：应用名 `Play Store` | `minSdk=26` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 28 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`True`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.pkuanumwk.vxoygooio.core.injects_core.Screen`
- `com.pkuanumwk.vxoygooio.bot.components.screencast.ScreencastStartActivity`
- `com.pkuanumwk.vxoygooio.bot.PermissionsActivity`
- `com.pkuanumwk.vxoygooio.bot.components.locker.LockerActivity`
- `com.pkuanumwk.vxoygooio.WebViewActivity`
- `com.pkuanumwk.vxoygooio.MainActivity`
- `com.pkuanumwk.vxoygooio.bot.components.locker.LockerActivity$DummyActivity`
- `com.pkuanumwk.vxoygooio.MainActivity2`
- `com.pkuanumwk.vxoygooio.bot.sms.ComposeSmsActivity`

### Services（前 10 个）
- `com.pkuanumwk.vxoygooio.bot.components.commands.NLService`
- `com.pkuanumwk.vxoygooio.bot.components.injects.system.InjAccessibilityService`
- `com.viewer.portal.service.HostService`
- `com.pkuanumwk.vxoygooio.bot.components.socks5.Socks5ProxyService`
- `com.pkuanumwk.vxoygooio.bot.components.screencast.ScreencastService`
- `com.pkuanumwk.vxoygooio.core.injects_core.Worker`
- `com.pkuanumwk.vxoygooio.core.PeriodicJobService`
- `com.pkuanumwk.vxoygooio.bot.sms.HeadlessSmsSendService`
- `com.pkuanumwk.vxoygooio.bot.components.injects.system.FullscreenOverlayService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://a.m.taobao.com/`
- `http://ab.alipay.com/agreement/contract.htm`
- `http://abroad.apilocate.amap.com/mobile/binary`
- `http://apilocate.amap.com/mobile/binary`
- `http://cdn-mum.alibabachengdun.com/sg7sX1/rYxU/pDDw/`
- `http://cgicol.amap.com/collection/collectData?src=baseCol&ver=v74&`
- `http://dualstack-a.apilocate.amap.com/mobile/binary`
- `http://dualstack-arestapi.amap.com/v3/geocode/regeo`
- `http://h5.m.taobao.com`
- `http://h5.m.taobao.com/tusou/album/index.html`
- `http://h5.m.taobao.com/tusou/history.html`
- `http://h5.m.taobao.com/tusou/image_editor/index.html`
- `http://h5.m.taobao.com/tusou/index.html`
- `http://item.taobao.com/item.htm`
- `http://login.m.taobao.com/minisdk/login.htm`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, cvv, otp, wallet, seed, install, overlay, chrome, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
