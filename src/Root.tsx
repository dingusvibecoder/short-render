import React from 'react';
import {Composition} from 'remotion';
import {ExChatbot} from './ex-chatbot/Full';
export const Root: React.FC = () => <Composition id="ExChatbot" component={ExChatbot} width={1080} height={1920} fps={30} durationInFrames={985} />;
