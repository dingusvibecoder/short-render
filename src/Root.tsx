import React from 'react';
import {Composition} from 'remotion';
import {TabsVid} from './tabs/Full';
export const Root: React.FC = () => <Composition id="TabsVid" component={TabsVid} width={1080} height={1920} fps={30} durationInFrames={414} />;
