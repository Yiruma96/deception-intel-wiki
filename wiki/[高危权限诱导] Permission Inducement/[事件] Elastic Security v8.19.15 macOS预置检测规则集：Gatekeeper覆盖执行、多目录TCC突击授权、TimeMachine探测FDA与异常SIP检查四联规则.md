# [事件] Elastic Security v8.19.15 macOS预置检测规则集：Gatekeeper覆盖执行、多目录TCC突击授权、TimeMachine探测FDA与异常SIP检查四联规则

- **追踪批次**：`Hop-162B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Elastic Security v8.19.15官方预置规则文档直接沉淀了四大macOS M1/M3核心端侧行为检测规则——Gatekeeper覆盖后执行、短时连续授予多用户目录TCC权限、探测TimeMachine.plist验证完全磁盘访问（FDA）及应用异常调用csrutil检查SIP状态，可直接映射至HSDR端侧检测引擎。

## 1. 机制与诱骗面综述

依据Elastic Security官方《Update v8.19.15 Prebuilt Rules Summary》生产级规则文档：针对macOS窃密木马与后渗透加载器最核心的权限探测与绕过行为，Elastic直接给出了四条高精度端侧检测原语：（1）`Gatekeeper Override and Execution`——捕获用户手动覆盖放行Gatekeeper后紧接着从可疑目录执行同一二进制的链路（精准命中M2/M3假安装器诱导放行）；（2）`Suspicious TCC Access Granted for User Folders`——捕获同一应用在极短时间内连续获批Desktop、Downloads与Documents多目录TCC授权的突击诱权特征（命中M1批量弹窗诱导）；（3）`Full Disk Access Permission Check`——捕获进程探测读取`/Library/Preferences/com.apple.TimeMachine.plist`以试探当前是否已拥有FDA全盘访问权的经典木马自检手法；（4）`Suspicious SIP Check by macOS Application`——捕获普通应用异常调用`csrutil`探测系统完整性保护（SIP）状态。

## 2. 端侧四阶段交互链

1. 恶意macOS安装包诱导受害者手动覆盖Gatekeeper拦截并从下载/临时目录启动执行（触发`Gatekeeper Override and Execution`） → 2. 落地载荷调用`csrutil`探测SIP状态并尝试读取`/Library/Preferences/com.apple.TimeMachine.plist`试探自身是否已具备FDA全盘访问权 → 3. 若未获FDA，恶意程序迅速连环弹窗诱导受害者连续点击允许Desktop、Downloads与Documents目录的TCC访问权 → 4. 端侧HSDR同步命中上述四联行为规则，在数据打包外传前即时阻断并隔离恶意进程

## 3. 核心要点提炼

> 探测`/Library/Preferences/com.apple.TimeMachine.plist`验证FDA、短时多目录TCC突击授权、Gatekeeper覆盖紧随执行与异常`csrutil`探针，构成macOS M1/M3四联高置信度端侧行为指纹。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR可直接将Elastic四联规则内化为原生Endpoint Security检测策略，对同一新装或未公证二进制连续命中“Gatekeeper覆盖执行 → 探测TimeMachine.plist/csrutil → 短时连获多目录TCC授权”触发自动阻断与进程挂起。

## 5. 一手验证来源

- [Update v8.19.15 Prebuilt Rules Summary | Elastic Security [8.19]](https://www.elastic.co/guide/en/security/8.19/prebuilt-rule-8-19-15-prebuilt-rules-8-19-15-summary.html)
