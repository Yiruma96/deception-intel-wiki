# [事件] Android CallRedirectionService与ROLE_CALL_REDIRECTION去电重定向劫持规范（2026-11更新）：冒充银行/反诈热线静默改拨至诈骗团伙

- **追踪批次**：`Hop-155A`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：2026年11月19日更新的Android去电重定向与Telecom框架规范明确Android 10+以CallRedirectionService与RoleManager.ROLE_CALL_REDIRECTION取代ACTION_NEW_OUTGOING_CALL，允许获角色授权的应用静默取消并改拨用户呼出的电话，构成比单纯拦来电更隐蔽的“主动拨打银行/警方热线被静默转接诈骗分子”高危诱骗链。

## 1. 机制与诱骗面综述

综合Android Developers于2026年11月19日更新的《Redirect a call》与《Telecom framework overview》：应用通过RoleManager.createRequestRoleIntent(RoleManager.ROLE_CALL_REDIRECTION)诱导用户在系统弹窗中将其设为“呼叫重定向应用”后，即可通过CallRedirectionService拦截用户从原生拨号盘主动拨出的任何号码，并在后台静默取消原呼叫、改由VoIP或指定号码重新路由。在针对中老年与高净值受害者的金融诈骗中，受害者即使保持警惕主动拨打银行卡背面官方客服热线或反诈中心号码核实，一旦手机已被恶意应用诱获ROLE_CALL_REDIRECTION角色，去电亦会被瞬间静默转接至假客服坐席。

## 2. 端侧四阶段交互链

1. 银行木马或冒充“省钱网络电话/防骚扰助手”的诈骗App调用RoleManager弹出系统“设为默认呼叫重定向应用（ROLE_CALL_REDIRECTION）”请求 → 2. 受害者误以为是话费优惠或防骚扰功能点击“设为默认” → 3. 当受害者起疑并主动在原生拨号盘拨打银行官方客服或反诈热线核验时，CallRedirectionService瞬间截断原呼叫并静默重定向至诈骗团伙VoIP号码 → 4. 端侧SG与HSDR需将侧载或非主流运营商/VoIP应用申请ROLE_CALL_REDIRECTION列为最高危金融欺诈特征，并在去电重定向触发时强制展示真实目标号码与拦截开关

## 3. 核心要点提炼

> Android CallRedirectionService赋予持ROLE_CALL_REDIRECTION角色的应用取消并重路由用户去电的能力，可令受害者主动拨打银行官方热线时被静默转接至诈骗坐席。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应高危拦截非知名企业通信/主流VoIP侧载应用申请ROLE_CALL_REDIRECTION；HSDR在去电目标为银行/官方短号且遭第三方CallRedirectionService改写时必须强阻断并告警。

## 5. 一手验证来源

- [Redirect a call | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/telecom/dialer-app/redirect-a-call)
- [Telecom framework overview | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/telecom)
