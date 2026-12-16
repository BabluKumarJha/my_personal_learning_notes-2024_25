import gym
import numpy as np
import pickle as pkl

from sarsa import EPSILON, NUM_EPISODES, next_state, next_action, total_reward, episode_length

cliffEnv = gym.make('CliffWalking-v0')
q_table = np.zeros(shape = (48,4))

# parameters
EPSILON = 0.1
ALPHA = 0.1
GAMMA = 0.9
NUM_EPISODES = 500

def policy(state, explore = 0.0):
    action = int(np.argmax(q_table[state]))
    if np.random.random() <=explore:
        action = int(np.random.randint(0,4))
    return action
for episode in range(NUM_EPISODES):
    done = False
    total_reward = 0
    episode_length = 0
    state = cliffEnv.reset()

    while not done:
        action = policy(state, EPSILON)
        next_state, reward, done, _ =cliffEnv.step(action)
        next_action = policy(next_state, EPSILON)


        q_table[state][action] += ALPHA * (reward + GAMMA * q_table[next_state][next_action] - q_table[state][action])

        state =next_state
        total_reward += reward
        episode_length +=1

    print(f'Episode: {episode+1} | Eposide Length: {episode_length} | Total Reward: {total_reward}.')

cliffEnv.close()
pkl.dump(q_table, open('q_learning_q_table.pkl', 'wb'))