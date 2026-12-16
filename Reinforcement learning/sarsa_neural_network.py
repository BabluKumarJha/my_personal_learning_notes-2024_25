import gym
import tensorflow as tf
from keras import Model, Input
from keras.layers import Dense

# Environment setup
env = gym.make('CartPole-v1', render_mode = 'rgb_array')

# Q Network architecture
net_input = Input(shape=(4,))
x = Dense(64, activation='relu')(net_input)
x = Dense(32, activation='relu')(x)
output = Dense(2, activation='linear')(x)
q_net = Model(inputs=net_input, outputs=output)

# Parameters
ALPHA = 0.001
EPSILON = 1.0
EPSILON_DECAY = 1.001
GAMMA = 0.99
NUM_EPISODES = 500
optimizer = tf.keras.optimizers.Adam(learning_rate=ALPHA)

# Policy with epsilon-greedy strategy
def policy(state, explore=0.0):
    if tf.random.uniform(()) < explore:
        return tf.random.uniform((), minval=0, maxval=2, dtype=tf.int32)
    return tf.argmax(q_net(state)[0], output_type=tf.int32)

# Training loop
for episode in range(NUM_EPISODES):
    done = False
    total_reward = 0
    episode_length = 0

    obs = env.reset()
    if isinstance(obs, tuple):  # For Gym >= 0.26
        obs = obs[0]
    state = tf.convert_to_tensor([obs], dtype=tf.float32)

    action = policy(state, EPSILON)

    while not done:
        next_obs, reward, terminated, truncated, _ = env.step(action.numpy())
        done = terminated or truncated

        next_state = tf.convert_to_tensor([next_obs], dtype=tf.float32)
        next_action = policy(next_state, EPSILON)

        target = reward + GAMMA * q_net(next_state)[0][next_action]
        if done:
            target = reward

        with tf.GradientTape() as tape:
            current_q = q_net(state)[0][action]
            loss = tf.square(target - current_q)
        grads = tape.gradient(loss, q_net.trainable_weights)
        optimizer.apply_gradients(zip(grads, q_net.trainable_weights))

        state = next_state
        action = next_action
        total_reward += reward
        episode_length += 1

    print(f"Episode: {episode} | Length: {episode_length} | Reward: {total_reward:.2f} | Epsilon: {EPSILON:.4f}")
    EPSILON = max(0.01, EPSILON / EPSILON_DECAY)

# Save the trained Q-network
q_net.save("sarsa_q_net_cartpole")
env.close()