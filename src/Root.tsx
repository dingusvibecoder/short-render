import React from 'react';
import {Composition} from 'remotion';
import {StTgravity} from './st-tgravity/Full';
export const Root: React.FC = () => <Composition id="StTgravity" component={StTgravity} width={1080} height={1920} fps={30} durationInFrames={1191} />;
