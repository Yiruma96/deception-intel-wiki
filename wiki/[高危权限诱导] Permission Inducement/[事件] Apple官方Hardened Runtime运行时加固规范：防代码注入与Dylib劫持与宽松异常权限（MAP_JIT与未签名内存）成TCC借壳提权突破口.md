# [事件] Apple官方Hardened Runtime运行时加固规范：防代码注入/Dylib劫持与宽松异常权限（MAP_JIT/未签名内存）成TCC借壳提权突破口

- **追踪批次**：`Hop-156B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档Hardened Runtime明确运行时加固协同SIP防御代码注入、动态库劫持与内存篡改且为公证前置硬条件，同时揭示若合法已公证App声明了宽松Runtime Exceptions（如禁用库校验或允许未签名可执行内存），将被攻击者借壳注入以继承其已获批的TCC高危权限。

## 1. 机制与诱骗面综述

Apple Developer官方《Hardened Runtime》阐明了macOS应用防运行期劫持的核心防线：Hardened Runtime与SIP协同工作，默认禁止代码注入、动态库（dylib）劫持与进程内存空间篡改，并作为通过Apple公证（Notarization）的强制门槛；但平台同时允许开发者为兼容JIT或插件生态申请特定Runtime Exceptions（如MAP_JIT、Allow Unsigned Executable Memory、Disable Library Validation等）。在macOS真实红队与黑产对抗中，正因为大量常见Electron/协作/工具App为了插件兼容而携带宽松的Hardened Runtime异常权限，且已被用户授予摄像头、麦克风、屏幕录制或完全磁盘访问权限，使其成为攻击者通过环境变量或插件注入“借壳继承TCC”的首选跳板。

## 2. 端侧四阶段交互链

1. 受害者Mac上已安装并授予屏幕录制/摄像头/辅助功能TCC权限的某合法公证应用，在其签名中保留了宽松的Hardened Runtime异常权限 → 2. 落地后的无权恶意软件无需再次弹出令人起疑的TCC系统授权框诱导用户，直接向该存在宽松异常的合法应用注入恶意dylib或脚本载荷 → 3. 恶意代码在目标进程上下文中执行，瞬间合法继承宿主已获批的全部TCC隐私权限完成静默录屏与窃密 → 4. 端侧SG与HSDR需重点盘点本机已获高危TCC权限且携带宽松Hardened Runtime异常的第三方应用，拦截异常DYLD注入与外部子进程拉起

## 3. 核心要点提炼

> Apple Hardened Runtime是公证前提与防dylib注入防线，但合法高权App若携带宽松Runtime Exceptions，极易沦为攻击者无弹窗借壳继承TCC权限的跳板。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应审计本机持有屏幕录制、完全磁盘访问或辅助功能权限的App是否携带Disable Library Validation等宽松异常，并严格监控针对这些高权进程的dylib加载与异常子进程行为。

## 5. 一手验证来源

- [Hardened Runtime | Apple Developer Documentation](https://developer.apple.com/documentation/security/hardened-runtime)
