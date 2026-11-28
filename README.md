# Seven-Step Method (SSM / 七步法) v2.0 — Formal Agent Skill

> **A Formal Decision-Making, Causal Attribution, and Epistemic Verification Protocol under Incomplete Information.**  
> 面向不完全信息、多目标冲突与高风险不可逆场景的形式化决策、系统归因与证据核验规约（Agent Skill 封装版）。

---

## 1. 形式化定义（Formal Specification）

设未收敛问题陈述为 $P$，七步法将其映射为具备可审计证据链与明确退出机制的结构化决定 $D$：

$$
\mathrm{SSM}: P \longrightarrow (O, F, S, A, N, E, X)
$$

| 算子符号 | 阶段名称（Formal Register） | 核心输出契约 | 关键防错机制 |
| :---: | :--- | :--- | :--- |
| $O$ | **定界（Delimitation）** | 目标状态（澄清/裁定/完成/止损）+ 主观交换报价（Offer） | 剥离可行性预审；区分主观报价与外部成交 |
| $F$ | **事实采样（Fact Sampling）** | `事实 / 推断 / 判断 / 未知` 四列隔离矩阵 | 严禁推断冒充事实；锁定 `UNKNOWN` 防中途洗白 |
| $S$ | **结构化（Structuring）** | `工具 / 外部限制（他者回应） / 历史轨迹`（+ 状态/条件） | 工具与外部限制强制分列（能力 $\neq$ 许可） |
| $A$ | **归因（Attribution）** | 十域判据前置扫描 + 候选方向集合（Candidate Set） | 域级四值与证据状态分层；严禁硬凑假候选 |
| $N$ | **下一动作（Next Action）** | 动作五元组帕累托筛选 + 施工四道门落盘 | 显式暴露余地归零风险；前三门未过禁入施工 |
| $E$ | **反馈（Feedback）** | 取证四层定级 + 基线前后帕累托/权衡核对 | 拦截退出码 `0` 等自述性留痕；核验恶化项下限 |
| $X$ | **退出（Exit / Escalation）** | 六选一有序短路出口 + `R1/R2/R3` 正交可靠性审结 | 跨轮次报价封顶硬熔断；防无限继续与越权执行 |

```mermaid
flowchart LR
    P["问题陈述 P"] --> O["3.1 定界 O"]
    O --> F["3.2 事实采样 F"]
    F --> S["3.3 结构化 S"]
    S --> A["3.4 十域归因 A"]
    A --> N["3.5 五项选优与四道门 N"]
    N --> E["3.6 四层取证与帕累托核对 E"]
    E --> X{"3.7 六选一出口 X"}
    X -->|"继续 / 换路"| N
    X -->|"重新定界"| O
    X -->|"停止：已完成 / 止损 / 等待 / 升级"| END["受控终态 D"]
```

---

## 2. 仓库结构与渐进式披露（Progressive Disclosure Architecture）

本仓库严格遵循跨平台 Agent Skill 规范构建，主入口 `SKILL.md` 保持精炼路由，28 份底层形式化规约按需检索加载：

```text
seven-step-method/
├── SKILL.md                                     # Agent Skill 标准定义与分级激活路由
├── README.md                                    # 架构总览与多平台部署说明
├── LICENSE                                      # CC BY-SA 4.0 许可协议
└── references/
    ├── 00_七步法_v2.0_正式版.md                  # 七步法 v2.0 完整形式化主干条款
    ├── 治理_版本成熟度与验证规约_v1.0.md         # 版本 × 成熟度 × 运行状态三轴治理规约
    ├── instruments/                             # A. 十六项现行挂载工具规约（01–16）
    │   ├── 01_定界两问.md
    │   ├── 02_完成定义与验收规约.md
    │   ├── 03_事实采样四列表.md
    │   ├── 04_问题表征结构化三维.md
    │   ├── 05_通用归因候选生成标准_v0.2.md
    │   ├── 06_归因搜索域速查矩阵.md
    │   ├── 07_U-004_灰值判断规约_六节点.md
    │   ├── 08_下一动作五项与帕累托核算.md
    │   ├── 09_施工四道门规约.md
    │   ├── 10_取证四层梯度规约.md
    │   ├── 11_六选一出口判定规约.md
    │   ├── 12_U-003_信息五问审计规约.md
    │   ├── 13_跨步语言与术语规约.md
    │   ├── 14_三种可靠性正交判据_R1-R3.md
    │   ├── 15_信息缺口分类与带未知推进判据.md
    │   └── 16_R-004_共因失效与冗余独立性审计.md
    ├── sub_instruments/                         # B. 挂载于工具 08 下的子规约
    │   ├── 08a_信息价值三项审计.md
    │   └── 08b_行动余地四项核算.md
    └── domains/                                 # C. 十项现行归因搜索域规约（域 05 已撤销）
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

## 3. 安装与挂载指南（Installation）

### 方式一：通用 Skills CLI 一键安装
```bash
npx skills add DynastyConting/seven-step-method
```

### 方式二：手动挂载至主流 Agent 全局技能目录

- **Antigravity IDE**：
  ```bash
  git clone https://github.com/DynastyConting/seven-step-method.git ~/.gemini/config/skills/qibu-fa
  ```
- **Claude Code**：
  ```bash
  git clone https://github.com/DynastyConting/seven-step-method.git ~/.claude/skills/qibu-fa
  ```
- **Hermes Agent**：
  ```bash
  git clone https://github.com/DynastyConting/seven-step-method.git ~/.hermes/skills/qibu-fa
  ```
- **项目级工作区挂载（Workspace-Scoped）**：
  克隆至任意代码仓库 `.agents/skills/qibu-fa/` 目录下即可随版本库共享。

---

## 4. 许可协议（License）

本规约文档体系采用 [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](./LICENSE) 许可发布。
