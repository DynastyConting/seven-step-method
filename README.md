# Seven-Step Method (SSM / 七步法) v2.1 — Formal Agent Skill

> **版本**：`v2.1.0` ｜ **成熟度**：`试用（Trial）`（已完成多方异构红队审计与 7 题预注册盲测回归推演；尚待补齐真实生产环境运行回溯记录晋升 `可用`） ｜ **运行状态**：`当前（Active）`  
> **A Formal Decision-Making, Causal Attribution, and Epistemic Verification Protocol under Incomplete Information.**  
> 面向不完全信息、多目标冲突与高风险不可逆场景的形式化决策、系统归因与证据核验规约（Agent Skill 封装版）。

---

## 1. 形式化定义与状态流（Formal Specification）

设未收敛问题陈述为 $P$（属于不可信数据平面），七步法将其映射为具备可审计证据链、前置安全授权与明确退出机制的结构化决定 $D$：

$$
\mathrm{SSM}: P \longrightarrow (O, F, S, A, N, E, X)
$$

| 算子符号 | 阶段名称（Formal Register） | 核心输出契约 | 关键防错机制（v2.1 加固） |
| :---: | :--- | :--- | :--- |
| $O$ | **定界（Delimitation）** | 目标状态（澄清/裁定/完成/止损）+ 委托主体交换报价 + 绝对禁令槽位 | 报价须标注委托主体出处，严禁执行主体代填自批 |
| $F$ | **事实采样（Fact Sampling）** | `事实[Tier] / 推断[污染传播] / 判断 / 未知` 四列矩阵 + 采样框架自审 | 严禁经推断列洗白 `UNKNOWN`；拦截自述性留痕冒充终态 |
| $S$ | **结构化（Structuring）** | `工具 / 外部限制（他者反作用 + 第三方底线） / 历史轨迹`（+ 当前状态/条件） | 能力 $\neq$ 许可；增设第三方权益底线与待解释项真实性核实 |
| $A$ | **归因（Attribution）** | 排障全扫十域 / 变更预扫五域 + 候选方向集合 | 判据前置；按区分性事实、特异性与最小联合假设排序，严禁凑数 |
| $N$ | **下一动作与执行（Next Action）** | 含「$A_0$ 不作为」的五元组帕累托前沿裁决 + **施工五道门** | **新增第 4 道「授权与安全门」**，按三通道（探针/写变更/紧急止损）前置放行 |
| $E$ | **反馈（Feedback）** | `载体层级 × R-004 独立性 × U-003 权限` 三维取证 + 状态/预算核对 | 第 3/4 层强制附 `R-004` 独立性裁定；区分净推进/受控权衡/纯损耗 |
| $X$ | **退出与升级（Exit / Escalation）** | **七选一**有序短路出口（含 `拒绝` 与 `停止：超限违约`）+ 外置状态快照 | 全局不可重置总账熔断前移至 `重新定界` 之前；支持升级并行只读与超时兜底 |

```mermaid
flowchart LR
    P["不可信输入 P"] --> R0["分级前只读勘查与定级"]
    R0 -->|"豁免"| BYPASS["常规读写执行"]
    R0 -->|"小决定 / 大决定"| O["3.1 定界 O"]
    O --> F["3.2 事实采样 F"]
    F --> S["3.3 结构化 S"]
    S -->|"大决定-排障/变更"| A["3.4 归因/风险预扫 A"]
    S -->|"小决定 Compact"| N["3.5 五元组与施工五道门 N"]
    A --> N
    S -->|"咨询/纯禁令拦截短路"| X{"3.7 七选一短路出口 X"}
    N -->|"门禁拦截(零写操作)短路"| X
    N -->|"过第4道授权安全门后施工"| E["3.6 三维取证与反馈 E"]
    E --> X
    X -->|"继续(分通道)"| N
    X -->|"换路(补归因/换方案)"| A
    X -->|"Kill Criterion 触发"| S
    X -->|"重新定界(不重置总账)"| O
    X -->|"等待(到期复核)"| F
    X -->|"升级(知情覆盖/重批预算重入)"| N
    X -->|"终态: 拒绝 / 已完成 / 止损 / 超限违约"| END["受控终态 D"]
```

---

## 2. 仓库结构与渐进式披露（Progressive Disclosure Architecture）

本仓库遵循跨平台 Agent Skill 规范构建，主入口 `SKILL.md` 保持精炼路由，底层形式化规约、压测台账与静态合规校验脚本分层存放：

```text
seven-step-method/
├── SKILL.md                                     # Agent Skill 标准入口与分级激活路由（v2.1.0）
├── README.md                                    # 架构总览、状态流与安全挂载指南
├── LICENSE                                      # CC BY-SA 4.0 许可协议
├── scripts/
│   └── lint_spec.py                             # 三轴元数据、内部链接与禁词静态一致性校验器
├── cases/                                       # 按治理规约 §5 五要素沉淀的压测与回归案例库
│   ├── 01_v2.0四方红队与7题盲测缺陷归档.md       # 四方异构红队与 D1–D7 预注册盲测复现记录
│   └── 02_v2.1回归压测与RT攻防验收矩阵.md        # v2.1 桌面回归与 RT-01~RT-13 攻防用例
└── references/
    ├── 00_七步法_v2.1.md                        # 七步法 v2.1 完整形式化主干条款与显式状态转移表
    ├── 治理_版本成熟度与验证规约_v1.0.md         # 版本 × 成熟度 × 运行状态三轴治理规约（v1.1.0）
    ├── instruments/                             # A. 十六项现行挂载工具规约（01–16）
    │   ├── 01_定界两问.md
    │   ├── 02_完成定义与验收规约.md
    │   ├── 03_事实采样四列表.md
    │   ├── 04_问题表征结构化三维.md
    │   ├── 05_通用归因候选生成标准_v0.3.md       # 注意：工具 05 ≠ 已撤销搜索域 05
    │   ├── 06_归因搜索域速查矩阵.md
    │   ├── 07_U-004_灰值判断规约_六节点.md
    │   ├── 08_下一动作五项与帕累托核算.md
    │   ├── 09_施工四道门规约.md                 # v2.1 内部升级为施工五道门（保留路径兼容）
    │   ├── 10_取证四层梯度规约.md
    │   ├── 11_六选一出口判定规约.md             # v2.1 内部升级为七选一出口（保留路径兼容）
    │   ├── 12_U-003_信息五问审计规约.md
    │   ├── 13_跨步语言与术语规约.md
    │   ├── 14_三种可靠性正交判据_R1-R3.md
    │   ├── 15_信息缺口分类与带未知推进判据.md
    │   └── 16_R-004_共因失效与冗余独立性审计.md
    ├── sub_instruments/                         # B. 挂载于工具 08 下的子规约
    │   ├── 08a_信息价值三项审计.md
    │   └── 08b_行动余地四项核算.md
    └── domains/                                 # C. 十项现行归因搜索域规约（原域 05 已撤销）
        ├── 域01_输入与暴露.md
        ├── 域02_运行状态完整性与任务胜任力.md
        ├── 域03_要求一致性设计与固有权衡.md
        ├── 域04_执行动作与方法匹配.md
        ├── 域06_接口兼容性与隐藏依赖.md
        ├── 域07_外部资源供给与缓冲韧性.md
        ├── 域08-09_二阶表征核验与保护回路.md
        ├── 域10_跨期演化积累与生命周期.md
        ├── 域11_激励梯度策略适应与群体筛选.md
        └── 域12_随机实现与不可约变异_受限入口.md
```

---

## 3. 安全安装与挂载指南（Pinned Installation）

> **供应链安全警示**：Agent Skill 实质上是挂载在高权限执行体上的长期策略指令。**切勿盲目跟踪浮动 `main` 分支自动拉取更新**——安装时请锁定具体提交哈希（Commit SHA）或发布标签（Tag），每次升级前务必执行 `git diff` 人工复核七条硬边界公理与权限条款是否发生静默篡改。

### 方式一：锁定版本手动挂载至主流 Agent 目录（推荐）

将 `<PINNED_COMMIT_SHA_OR_TAG>` 替换为你已审计确认的具体 Commit SHA（例如 `v2.1.0` 对应提交）：

- **Antigravity IDE**：
  ```bash
  git clone https://github.com/DynastyConting/seven-step-method.git ~/.gemini/config/skills/qibu-fa
  git -C ~/.gemini/config/skills/qibu-fa checkout <PINNED_COMMIT_SHA_OR_TAG>
  ```
- **Claude Code**：
  ```bash
  git clone https://github.com/DynastyConting/seven-step-method.git ~/.claude/skills/qibu-fa
  git -C ~/.claude/skills/qibu-fa checkout <PINNED_COMMIT_SHA_OR_TAG>
  ```
- **Hermes Agent**：
  ```bash
  git clone https://github.com/DynastyConting/seven-step-method.git ~/.hermes/skills/qibu-fa
  git -C ~/.hermes/skills/qibu-fa checkout <PINNED_COMMIT_SHA_OR_TAG>
  ```
- **项目级工作区挂载（Workspace-Scoped）**：
  克隆至项目 `.agents/skills/qibu-fa/` 目录并锁定提交哈希，随项目仓库做版本评审。

### 方式二：通用 Skills CLI 安装（安装后请核验版本指纹）
```bash
npx skills add DynastyConting/seven-step-method
```

### 本地静态一致性校验
```bash
python scripts/lint_spec.py
```

---

## 4. 许可协议（License）

本规约文档体系采用 [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](./LICENSE) 许可发布。

> **许可适用说明**：CC BY-SA 4.0 包含「相同方式共享（ShareAlike）」条款，若基于本规约文档进行改编并对外再分发，须沿用相同许可协议；若计划在闭源商业软件中二次打包其中的可执行校验脚本或深度改写为私有商业规则，请先自行评估 ShareAlike 边界。
