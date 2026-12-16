import gym
import numpy as np
import pickle as pkl

# Create the environment
env = gym.make('CliffWalking-v0')
q_table = np.zeros((48, 4)) # 48 rows and 4 columns

# ε-greedy policy function
def policy(state, epsilon=0.1):
    action = int(np.argmax(q_table[state]))
    if np.random.rand() < epsilon:
        action =  int(np.random.randint(0, 4))
    return action

# Hyperparameters
EPSILON = 0.1   # Exploration rate
ALPHA = 0.1     # Learning rate
GAMMA = 0.9     # Discount factor
NUM_EPISODES = 500

for episode in range(NUM_EPISODES):
    state = env.reset()


    done = False
    total_reward = 0
    episode_length = 0

    while not done:
        action = policy(state, EPSILON)
        next_state, reward, done, _ = env.step(action)
        next_action = policy(next_state, EPSILON)

        # SARSA update rule
        q_table[state][action] += ALPHA * (
            reward + GAMMA * q_table[next_state][next_action] - q_table[state][action]
        )

        state = next_state
        action = next_action
        total_reward += reward
        episode_length += 1

    print(f"Episode {episode+1} | Episode Length: {episode_length} | Total Reward: {total_reward}")

env.close()

pkl.dump(q_table,open('sarsa_q_table.pkl','wb'))
print("Training Complete. Q Table Saved")