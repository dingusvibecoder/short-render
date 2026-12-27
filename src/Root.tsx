import React from 'react';
import {Composition} from 'remotion';
import {Yawn} from './yawn/Full';
export const Root: React.FC = () => <Composition id="Yawn" component={Yawn} width={1080} height={1920} fps={30} durationInFrames={1530} />;
