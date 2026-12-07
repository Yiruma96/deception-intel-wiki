# [事件] Android 10通信安全特性演进（2026-12更新）：免READ_CALL_LOG来电筛选（CallScreeningService）与去电重定向API确立

- **追踪批次**：`Hop-155A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月4日更新的Android 10特性与API总览确立了免READ_CALL_LOG即可静默拒接陌生来电的CallScreeningService与替代广播的CallRedirectionService，并强制将拦截记录写入通话记录以提升透明度，刻画防骚扰伪装App借来电筛选静默屏蔽反诈劝阻电话的演进起点。

## 1. 机制与诱骗面综述

Android Developers官方《Android 10 features and APIs》（2026年12月4日更新）记录了现代Android通信拦截角色体系的奠基变更：一方面推出无需申请敏感READ_CALL_LOG即可识别并静默拒接非通讯录来电的CallScreeningService（同时强制将拒接记录留痕于系统通话记录以保障透明度）；另一方面正式废弃NEW_OUTGOING_CALL广播并确立CallRedirectionService接口。诈骗分子正是利用“不需要通话记录权限、看起来很安全”的防骚扰伪装，诱骗受害者授予来电筛选角色，从而在盗刷窗口期将银行核验与反诈中心陌生来电静默拦截。

## 2. 端侧四阶段交互链

1. 诈骗App伪装为“纯净无隐私收集的防骚扰来电识别”，利用Android 10+ CallScreeningService无需申请READ_CALL_LOG的低敏感特性降低用户防备 → 2. 受害者将其设为默认来电筛选应用后，恶意服务在后台静默拒接所有不在通讯录中的银行风控回拨与反诈劝阻来电 → 3. 尽管系统会在通话记录中留痕“已拦截来电”，但受害者在持续语音/聊天洗脑期间极少主动翻看通话记录，直至资金被转空才发觉 → 4. 端侧防线需在检测到非主流防骚扰App静默拦截银行/反诈官方号码时立即弹出强桌面警示

## 3. 核心要点提炼

> Android 10确立免READ_CALL_LOG的CallScreeningService与CallRedirectionService角色体系，被伪装防骚扰App广泛用于静默屏蔽银行与反诈劝阻来电。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应监控第三方CallScreeningService对银行客服短号及反诈劝阻热线的静默拒接事件，一旦命中立即打破静默并弹出反诈提醒。

## 5. 一手验证来源

- [Android 10 features and APIs - Android Developers](https://developer.android.com/about/versions/10/features)
