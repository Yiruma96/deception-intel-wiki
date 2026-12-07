# [事件] Kaspersky剖析Fakecalls安卓银行通话劫持木马：静默拦截银行官方去电与预录韩语坐席语音骗取卡片凭据

- **追踪批次**：`Hop-160A`
- **涉及地区**：东亚（韩国）
- **披露/更新时间**：2022-04
- **§0 准入自检**：Kaspersky技术披露Fakecalls安卓银行木马：借默认拨号器与通话权限静默拦截受害者主动拨打的真实银行官方热线，在伪造通话界面中播放预录银行语音问候并暗中转接至诈骗坐席，精准覆盖A7默认拨号器劫持与去电改拨的经典端侧诱骗闭环。

## 1. 机制与诱骗面综述

依据Kaspersky发布的《“Hello, it's me”: Fakecalls' Trojan imitates phone conversations with bank employees》披露报告：Fakecalls是一款专精于通话劫持（A7）的Android银行木马，主要针对韩国金融用户。不同于常规木马仅被动等待受害者打开网银，Fakecalls在诱导用户安装并授予通话、通讯录与默认拨号/拦截权限后，会持续监听外拨号码——一旦受害者起疑并主动拨打银行背面印制的真实官方客服热线核实情况，Fakecalls立即静默挂断或截断真实运营商呼叫，同时在屏幕上渲染与真实系统完全一致的“正在通话（显示官方银行号码）”界面，先播放预录的逼真韩语银行语音问候（如“您好，感谢致电本行，当前坐席繁忙请稍候”），再无缝接入诈骗分子操控的网络语音通道，以“官方客服”身份套取银行卡号、CVV、PIN与短信验证码。

## 2. 端侧四阶段交互链

1. 受害者因贷款申请或银行优惠短信诱导侧载安装仿冒知名银行的Fakecalls APK，并在启动页被诱导授予通话管理、通讯录、短信与默认拨号权限 → 2. 受害者随后接到可疑信息或起疑，亲自拨打银行官方客服电话试图核实真伪 → 3. Fakecalls截获去电并将真实通话静默断开，同时弹出高仿原生通话界面显示银行官方号码，播放预录的官方韩语语音问候并暗中转接至诈骗团伙 → 4. 受害者深信自己拨通了真银行，毫无防备地在电话中报出完整支付凭据与短信验证码导致资金被盗

## 3. 核心要点提炼

> Fakecalls证明A7默认拨号器与去电拦截权限可彻底击穿“受害者主动回拨官方热线核实”的最后一道人类常识防线，必须从端侧严控通话角色与外拨改道。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需严控非系统/非知名通讯App申请`ROLE_DIALER`、`PROCESS_OUTGOING_CALLS`与`CallRedirectionService`，并在检测到第三方App于用户拨打银行/政务热线时强行中断真实电信呼叫并切换自绘通话界面或VoIP通道时立即阻断；3B Agent应对假借贷款/银行App名义索要默认拨号器权限的行为强告警。

## 5. 一手验证来源

- [“Hello, it's me”: Fakecalls' Trojan imitates phone conversations with bank employees - Kaspersky](https://www.kaspersky.com/about/press-releases/hello-its-me-fakecalls-trojan-imitates-phone-conversations-with-bank-employees)
